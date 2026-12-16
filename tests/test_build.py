import importlib.util
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('build', ROOT / 'build.py')
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)


class BuildTests(unittest.TestCase):
    def test_no_tm_output_from_other_directory_is_reproducible(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / 'new.dic'
            command = [sys.executable, str(ROOT / 'build.py'), '--no-tm', '--output', str(output)]
            subprocess.run(command, cwd=folder, check=True, capture_output=True)
            self.assertEqual(output.read_bytes(), (ROOT / 'sv_SE.dic').read_bytes())
            subprocess.run(command, cwd=folder, check=True, capture_output=True)
            self.assertEqual(output.read_bytes(), (ROOT / 'sv_SE.dic').read_bytes())

    def test_repairs_count_duplicates_and_missing_final_newline(self):
        with tempfile.TemporaryDirectory() as folder:
            base, output = Path(folder) / 'base.dic', Path(folder) / 'out.dic'
            base.write_text('99\nUbuntu/XY\nord/AB\nord/AB', encoding='utf-8')
            subprocess.run([sys.executable, str(ROOT / 'build.py'), '--base', str(base),
                            '--output', str(output)], check=True, capture_output=True)
            self.assertEqual(output.read_text(), '2\nUbuntu/XY\nord/AB\n')

    def test_build_removes_plugin_spellings_from_base_dictionary(self):
        with tempfile.TemporaryDirectory() as folder:
            base, output = Path(folder) / 'base.dic', Path(folder) / 'out.dic'
            base.write_text(
                '6\nplugin/A\nplugins/A\nplug-in/A\nplug-ins/A\n'
                'pluginhanterare/XY\ninsticksmodul/XY\n', encoding='utf-8')
            subprocess.run([sys.executable, str(ROOT / 'build.py'), '--no-tm',
                            '--base', str(base), '--output', str(output)],
                           check=True, capture_output=True)
            self.assertEqual(output.read_text(encoding='utf-8'),
                             '1\ninsticksmodul/XY\n')

    def test_missing_database_preserves_output(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / 'out.dic'
            output.write_text('keep me')
            result = subprocess.run([sys.executable, str(ROOT / 'build.py'), '--output', str(output),
                                     '--tm-db', str(Path(folder) / 'absent.db')], capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(output.read_text(), 'keep me')
            self.assertFalse((Path(folder) / 'absent.db').exists())

    def test_checker_failure_propagates(self):
        with patch.object(build.subprocess, 'run', side_effect=subprocess.CalledProcessError(1, 'hunspell')):
            with self.assertRaises(subprocess.CalledProcessError):
                build.check_hunspell({'ord'}, '/missing/dictionary')

    @unittest.skipUnless(shutil.which('hunspell'), 'Hunspell is required')
    def test_spelling_in_both_dictionaries(self):
        good = {'dator', 'översättning', 'stavningskontroll', 'programvara',
                'inställningar', 'användargränssnitt', 'filhanterare',
                'säkerhetskopia', 'avlarmning', 'radarreflektivitet', 'vindbyhastighet', 'AEMET', 'AdGuard', 'BLUETTI', 'EPH', 'Ember', 'Energy', 'Foreca', 'JPG', 'Jellyfin', 'RainbowMiner', 'Seafile', 'Solyx', 'Weather', 'WebDAV', 'BLUETTI-kraftstationen', 'Ember-appen', 'Ember-konto', 'Ember-lösenordet', 'Energy-appen', 'Foreca-API:t', 'Jellyfin-servern', 'JPG-filer', 'Seafile-biblioteket', 'Seafile-servern', 'SHC', 'SHC:ns', 'Solyx-appen', 'WebDAV-servern', 'regnradarprognos', 'operativsystem', 'webbläsare',
                'lösenfras', 'meddelandekö', 'symlänk', 'filbläddrare', 'standardindata', 'USB-dongel', 'usb-dongel',
                'åsidosättning', 'fjärrvärd', 'trädvy', 'skogshuggartält',
                'datakällobjekt', 'vertexfärg', 'sci-fi', 'sci-fi-stöt',
                'sci-fi-explosion', 'sci-fi-larm', 'sci-fi-utrustning', 'slädbjällror',
                'susljud', 'hissklocka', 'sonarsignal',
                'fläktlägeskommando', 'fläktlägeskommandon', 'redoxpotential', 'IPS', 'IPS-motor', 'Météo-France', 'TCL', 'TCL-trafikvarningar', 'iZone', 'iZone-systemet', 'Fitbit', 'Fitbit-integrationen', 'Fitbit-integrationsposter', 'Health', 'Health-integrationen', 'Homematic', 'Homematic IP', 'INDI', 'Allsky', 'resruttinställning', 'resruttinställningen', 'resruttinställningar', 'resruttinställningarna', 'linjekod', 'linjekoden', 'linjekoder', 'linjekoderna', 'DSM', 'DSM-användaren', 'DSM:s', 'DVR', 'DVR-servern', 'gRPC', 'MOSFET', 'MOSFET-temperatur', 'NAS', 'NAS:en', 'NAS:ens', 'Ready', 'Routeplanner', 'SG', 'SG Ready', 'SofarCloud', 'SofarCloud-appen', 'Station', 'Surveillance', 'Surveillance Station', 'VLP', 'VLP-filen', 'Växelriktarläge', 'proxyn', 'proxyer', 'proxyerna',
                'svänglägeskommando', 'svänglägeskommandon',
                'Homee', 'homee-enheten', 'Portainers', 'emojier', 'emojierna', 'emojikortkoder'}
        good.update({'Secure', 'Mail', 'Harmony', 'HEOS', 'HEOS-konto', 'HEOS-kontot',
                     'HEOS-konton', 'HEOS-kontona', 'råkommando', 'råkommandot',
                     'råkommandon', 'råkommandona', 'Råkommando', 'boostperiod',
                     'boostperioden', 'boostperioder', 'boostperioderna', 'Boostperiod',
                     'boostfunktion', 'boostfunktionen', 'boostfunktioner', 'boostfunktionerna',
                     'HAP', 'HAP:s', 'SGTIN', 'HAP-konfiguration', 'BidCoS-RF',
                     'CCU', 'Homegear', 'XML-RPC', 'Klimatprofilsindex',
                     'klimatprofilsindex', 'klimatprofilsindexet',
                     'Hue', 'Hue-scen', 'Hue-scenen', 'Hue-scener', 'Hue-scenerna',
                     'Hue-brygga', 'Hue-bryggan', 'Hue-bryggor', 'Hue-bryggorna',
                     'Hue-appen', 'Hue-gruppen', 'Hue-rummet', 'V2', 'V2-brygga',
                     'V2-bryggor', 'Jinja2-mall', 'Jinja2-mallen', 'Jinja2-mallar',
                     'Jinja2-mallarna', 'slug', 'sluggen', 'sluggar', 'sluggarna', 'intent-skript',
                     'intent-skriptet', 'intent-skriptets', 'multiroom',
                     'multiroom-ljudsystem', 'multiroom-ljudsystemet',
                     'multiroom-ljudsystemen', 'IFTTT-händelse',
                     'IFTTT-händelsen', 'IFTTT-händelser', 'IFTTT-händelserna',
                     'IFTTT-webhook', 'IFTTT-webhooken', 'IFTTT-webhooks',
                     'IFTTT-webhookarna', 'IHC-resurs', 'IHC-resursen',
                     'IHC-resursens', 'IHC-styrenhet', 'IHC-styrenheten',
                     'IHC-styrenheter', 'IHC-styrenheterna', 'IM', 'IM:s',
                     'DIP-switch', 'DIP-switchen', 'DIP-switchens',
                     'Faskorrigering', 'Faskorrigeringen', 'högpassfrekvens',
                     'högpassfrekvensen', 'Högpassläge', 'iperf3',
                     'iperf3-server', 'iperf3-servern', 'ISY', 'ISY-enhet',
                     'ISY-enheten', 'ISY-enheter', 'ISY-mapp', 'ISY-mappen',
                     'ISY-måttenhet', 'ISY-måttenheten', 'ISY-nod', 'ISY-noden',
                     'ISY-program', 'ISY-programmet', 'ISY-programkommando',
                     'ISY-programkommandot', 'lågpassfrekvens', 'lågpassfrekvensen',
                     'NodeServer', 'NodeServer-nod', 'NodeServer-noder',
                     'nodkommando', 'nodkommandot', 'UOM', 'X10', 'X10-huskod',
                     'X10-huskoden'})
        good.update({'Aqara', 'Croma', 'Developer', 'Finder', 'Glances', 'Magic', 'SoH', 'Twinkly', 'Aqara-integrationen', 'Croma-TV', 'IR-TV', 'Twinkly-enhet', 'ersättningsapp'})
        good.update({'Imou', 'Imous', 'apphemlighet', 'apphemligheten',
                     'apphemligheter', 'apphemligheterna', 'datapunkttyp',
                     'datapunkttypen', 'datapunkttyper', 'datapunkttyperna',
                     'aliaset', 'aliasen', 'aliaser', 'aliaserna',
                     'Gemini', 'Gemini-modeller', 'Gemini-modellerna',
                     'Insteon', 'Insteon-integreringen',
                     'Threema', 'SwitchBot', 'SwitchBots', 'SwitchBot-appen',
                     'SmartyPlants', 'SmartyPlants-appen', 'WiZ', 'WiZ-enheten',
                     'Acmeda', 'Acmeda-hubben', 'Rejseplanen.dk', 'pollning',
                     'pollningen', 'pollningar', 'pollningarna', 'pollningsintervall',
                     'avfrågningsintervall'})
        good.update({'Ambi', 'Ambiclimate', 'Ambiclimate-integrationen',
                     'Ambiclimate-tjänster', 'Circle', 'Circle-integrationen',
                     'Circle-integrationer', 'Circle-integrationsposter',
                     'Labs', 'Logi', 'Logitech', 'Safe', 'Elmax', 'KD101'})
        good.update({'förinfusion', 'förinfusionen', 'förinfusioner', 'förinfusionstid',
                     'arsin', 'arsinen', 'arsiner', 'arsinerna',
                     'pull-begäran', 'pull-begäranden',
                     'Pull-begäran', 'Pull-begäranden',
                     'läckagepuls', 'läckagepulsen', 'läckagepulser',
                     'läckagepulserna', 'aviseringstagg', 'aviseringstaggen',
                     'aviseringstaggar', 'aviseringstaggarna', 'PM5',
                     'Transmogrifier', 'Transmogrifier-komponenten',
                     'AirQ', 'Climate', 'Pure', 'TVOC', 'Pure-känslighet',
                     'LiDAR', 'LiDAR-sensor', 'LiDAR-sensorn', 'VibraRise',
                     'NAT-loopback', 'Alice-blå', 'Ping', 'ping',
                     'pingpaket', 'pingpaketen', 'PCP', 'NAT-PMP', 'UPnP', 'Zodiac',
                     'Blomvit', 'blomvit', 'Dimrosa', 'dimrosa', 'Djuprosa', 'djuprosa',
                     'Gainsboro-grå', 'gainsboro-grå', 'Mellanlila', 'mellanlila',
                     'parisermorötter', 'Saucisson', 'saucisson', 'Romanesco', 'Romanesco-buketter', 'romanesco', 'snapper', 'Simiao', 'Sheyang', 'potatisnudlar', 'sous-vide', 'SolarSave', 'PowerWash', 'QuickPowerWash', 'sockerärt', 'sockerärter', 'sockerärterna', 'Ristretto', 'Poularde', 'Poulardebröst', 'Schupfnudeln', 'Papayavisp', 'papayavisp', 'Rosenbrun', 'rosenbrun',
                     'Gullrisgul', 'gullrisgul'})
        bad = {'zzqxxzz', 'stavvningskontroll'}
        for name in ('sv_SE', 'sv_SE_expanded'):
            with self.subTest(dictionary=name):
                self.assertEqual(build.check_hunspell(good | bad, ROOT / name), bad)

    @unittest.skipUnless(shutil.which('hunspell'), 'Hunspell is required')
    def test_autospara_verb_forms(self):
        # Swedish University documentation uses the regular verb form "autosparar".
        good = {'autospara', 'autosparar', 'autosparade', 'autosparat',
                'autosparande', 'autosparning'}
        for name in ('sv_SE', 'sv_SE_expanded'):
            with self.subTest(dictionary=name):
                self.assertEqual(build.check_hunspell(good, ROOT / name), set())

    @unittest.skipUnless(shutil.which('hunspell'), 'Hunspell is required')
    def test_project_vocabulary_inflections_and_compounds(self):
        good = {line.strip() for line in (ROOT / 'test-words.txt').read_text().splitlines()
                if line.strip() and not line.lstrip().startswith('#')}
        good.update({'katt', 'katten', 'katter', 'katterna', 'katternas',
                     'springa', 'springer', 'sprang', 'sprungit', 'fallucka',
                     'kvävemonoxidnivå', 'kvävemonoxidnivån', 'kvävemonoxidnivåer',
                     'kvävemonoxidnivåns', 'kvävemonoxidnivåerna', 'kvävemonoxidnivåernas',
                     'rumsbörvärde', 'rumsbörvärdet', 'rumsbörvärden', 'rumsbörvärdena',
                     'röstkön', 'röstkönet', 'röstkönets',
                     'Varmvattenhysteres', 'Varmvattenhysteresen',
                     'Varmvattenhystereser', 'Varmvattenhystereserna',
                     'frånslag', 'frånslaget', 'frånslagen',
                     'Zigbee-flashläge', '17TRACK', '17TRACK-API:t',
                     'TVOC-sensor', 'TVOC-sensorn', 'dimning', 'dimningen', 'Chess960',
                     'Base64', 'Base64-kodad', 'Base64-kodade',
                     'Toon', 'Toon-display', 'Toon-displayen',
                     'ljusstyrkeintervall', 'Ljusstyrkeintervall', 'ljusstyrkeintervallet',
                     'autolåsning', 'autolåsningen', 'NVR', 'Lockguard', 'Protect',
                     'Protect-instans', 'Protect-instanser', 'Protect-instanserna',
                     'SmartCam', 'UPB', 'UPB-scen', 'VelbusLink', 'ViCare',
                     'ViCare-läge', 'ViCare-läget', 'Viessmann', 'Vizio',
                     'jonisator', 'jonisatorn', 'jonisators', 'jonisatorns',
                     'jonisatorer', 'jonisatorerna', 'jonisatorernas',
                     'Elmax-panel', 'Elmax-panelen', 'Elmax-paneler', 'Elmax-panelerna'})
        bad = {'bilbil', 'datordator', 'falllucka', 'smörgåss', 'säkerhett', 'översätning', 'bossh', 'slädbjällrorr', 'sussljud', 'sci-fi-stot', 'hissklockkka', 'sonarsignall', 'fläktlägeskommandonn', 'svänglägeskommandonn', 'emojiiier'}
        # Historical project names, script names and instrument vocabulary
        # belong to the supplementary dictionary, including English name parts.
        project = set((ROOT / 'tests' / 'expanded-project-words.txt').read_text().splitlines())
        self.assertTrue({'Remote', 'Monitoring', 'Music'} <= project)
        self.assertFalse(project & good)
        self.assertEqual(build.check_hunspell(good | bad | {'Remote', 'Monitoring', 'Music'},
                                              ROOT / 'sv_SE'), bad | {'Remote', 'Monitoring', 'Music'})
        self.assertEqual(build.check_hunspell(good | bad | project, ROOT / 'sv_SE_expanded'), bad)

    def test_invalid_database_preserves_output(self):
        with tempfile.TemporaryDirectory() as folder:
            output, db = Path(folder) / 'out.dic', Path(folder) / 'invalid.db'
            output.write_text('keep me')
            db.write_text('not sqlite')
            result = subprocess.run([sys.executable, str(ROOT / 'build.py'), '--output', str(output),
                                     '--tm-db', str(db)], capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(output.read_text(), 'keep me')
            self.assertEqual(db.read_text(), 'not sqlite')

    @unittest.skipUnless(shutil.which('hunspell'), 'Hunspell is required')
    def test_real_missing_dictionary_fails(self):
        with tempfile.TemporaryDirectory() as folder:
            with self.assertRaises(subprocess.CalledProcessError):
                build.check_hunspell({'ord'}, Path(folder) / 'missing')

    @unittest.skipUnless(shutil.which('hunspell'), 'Hunspell is required')
    def test_home_assistant_product_compounds(self):
        good = {'Plex', 'Plex-server', 'Plex-servern', 'SolarEdge',
                'SolarEdge-anläggnings-ID', 'Soma', 'Soma-integrationen',
                'Bluesound', 'Bluesound-spelare', 'Bluesound-spelaren',
                'Environment', 'Canada', 'Hydro-Québec',
                'Hydro-Québecs', 'nowcast'}
        for name in ('sv_SE', 'sv_SE_expanded'):
            with self.subTest(dictionary=name):
                self.assertEqual(build.check_hunspell(good, ROOT / name), set())

    @unittest.skipUnless(shutil.which('hunspell'), 'Hunspell is required')
    def test_swedish_request_queue_compound(self):
        # Established Swedish technical usage: Adobe Workfront and Microsoft ASP.NET docs.
        good = {'begärandekö', 'begärandekön', 'begärandeköer',
                'begärandeköerna', 'begärandekös', 'begärandeköns',
                'begärandeköers', 'begärandeköernas'}
        for name in ('sv_SE', 'sv_SE_expanded'):
            with self.subTest(dictionary=name):
                self.assertEqual(build.check_hunspell(good, ROOT / name), set())

    @unittest.skipUnless(shutil.which('hunspell'), 'Hunspell is required')
    def test_icon_theme_compound(self):
        for name in ('sv_SE', 'sv_SE_expanded'):
            with self.subTest(dictionary=name):
                self.assertEqual(build.check_hunspell({'ikontema'}, ROOT / name), set())

    @unittest.skipUnless(shutil.which('hunspell'), 'Hunspell is required')
    def test_swedish_consonant_deletion(self):
        # Isof: https://frageladan.isof.se/faqs/31080
        # Hyphenated spellings are accepted here; line-breaking is a separate task.
        good = {'fallucka', 'ägg-gula', 'nattågen', 'glass-strut', 'till-låta', 'missköta', 'jobb-bevakning', 'tillåta', 'dammoln', 'natt-tåg', 'glasstrut', 'topposition', 'äggulor', 'miss-sköta', 'glass-skål', 'toppositioner', 'dammolnen', 'tillåter', 'äggula', 'jobbevakning', 'nattåg', 'topp-position'}
        bad = {'dammmoln', 'falllucka', 'natttåg', 'tilllåta', 'misssköta', 'toppposition', 'jobbbevakning', 'ägggula', 'glassstrut'}
        for name in ('sv_SE', 'sv_SE_expanded'):
            with self.subTest(dictionary=name):
                self.assertEqual(build.check_hunspell(good | bad, ROOT / name), bad)

    @unittest.skipUnless(shutil.which('hunspell'), 'Hunspell is required')
    def test_plugin_spellings_are_rejected(self):
        rejected = {'plugin', 'plugins', 'plug-in', 'plug-ins',
                    'pluginberoende', 'pluginhanterare'}
        for name in ('sv_SE', 'sv_SE_expanded'):
            with self.subTest(dictionary=name):
                self.assertEqual(build.check_hunspell(rejected, ROOT / name), rejected)

    def test_dictionaries_forbid_plugin_spellings(self):
        for filename in ('sv_SE.dic', 'sv_SE_expanded.dic'):
            with self.subTest(filename=filename):
                lines = (ROOT / filename).read_text(encoding='utf-8').splitlines()[1:]
                plugin_lines = {line.lower() for line in lines
                                if 'plugin' in line.split('/')[0].split('\t')[0].lower()
                                or line.split('/')[0].split('\t')[0].lower() in {'plug-in', 'plug-ins'}}
                self.assertEqual(plugin_lines, set())

    @unittest.skipUnless(shutil.which('hunspell'), 'Hunspell is required')
    def test_godot_root_node_term_and_inflections(self):
        accepted = {'rotnod', 'rotnoden', 'rotnods', 'rotnodens'}
        for name in ('sv_SE', 'sv_SE_expanded'):
            with self.subTest(dictionary=name):
                self.assertEqual(build.check_hunspell(accepted, ROOT / name), set())

    @unittest.skipUnless(shutil.which('hunspell'), 'Hunspell is required')
    def test_godot_swedish_graphics_and_vertex_terms(self):
        accepted = {
            'bildark', 'bildarket', 'bildarkets', 'bildarken', 'bildarkens',
            'bildarkstextur', 'bildarkstexturen', 'bildarkstexturer',
            'bildarkstexturerna', 'bildarksbaserade', 'hörnpunktsanimering',
            'hörnpunktsfärger', 'hörnpunktsfunktionen', 'hörnpunktsljussättning',
            'hörnpunktspositionerna', 'hörnpunktsskuggprogrammet',
        }
        for name in ('sv_SE', 'sv_SE_expanded'):
            with self.subTest(dictionary=name):
                self.assertEqual(build.check_hunspell(accepted, ROOT / name), set())

    def test_dictionary_counts_and_exact_duplicates(self):
        for filename in ('sv_SE.dic', 'sv_SE_expanded.dic'):
            with self.subTest(filename=filename):
                lines = (ROOT / filename).read_text().splitlines()
                self.assertEqual(int(lines[0]), len(lines) - 1)
                self.assertNotIn('', lines[1:])
                self.assertEqual(len(lines) - 1, len(set(lines[1:])))


if __name__ == '__main__':
    unittest.main()
