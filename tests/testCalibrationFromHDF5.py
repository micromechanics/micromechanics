#!/usr/bin/python3
import json
import shutil
import tempfile
import traceback
import unittest
from pathlib import Path
import h5py
from micromechanics.indentation import Indentation
from micromechanics.indentation.tip import Tip

class TestStringMethods(unittest.TestCase):
	def test_main(self):
		try:
			### MAIN ###
			print('**PURPOSE**\nTip area function and sample Poisson ratio that a converter stores in '
				  'post_test_analysis/com_github_micromechanics are used; the user overrides them after loading; '
				  'a file without them falls back to the defaults (perfect tip, 0.3).')
			with tempfile.TemporaryDirectory() as tmp:
				fileName = str(Path(tmp)/'N1_1.hdf5')
				shutil.copy('examples/FischerScope/N1_1.hdf5', fileName)
				# file without values: defaults
				i = Indentation(fileName)
				self.assertEqual((i.nuMat, i.tip.shape, i.model['modulusTip']), (0.3, 'perfect', 1140))
				i.datafile.close()
				with h5py.File(fileName, 'r+') as fOut:
					group = fOut.require_group('post_test_analysis').require_group('com_github_micromechanics')
					group.attrs['tip'] = json.dumps({'prefactors': [24.5, 100.0], 'modulus': 1000.0, 'poisson': 0.1})
					group.attrs['nuMat'] = 0.18
				# file with values
				i = Indentation(fileName)
				self.assertEqual((i.nuMat, i.tip.shape, list(i.tip.areaPrefactors)), (0.18, 'iso', [24.5, 100.0]))
				self.assertEqual((i.model['modulusTip'], i.model['nuTip']), (1000.0, 0.1))
				# the file replaces constructor arguments; the user overrides after loading; model={...} wins
				i = Indentation(fileName, nuMat=0.25, tip=Tip(), model={'nuTip': 0.07})
				self.assertEqual((i.nuMat, i.tip.shape, i.model['nuTip'], i.model['modulusTip']), (0.18, 'iso', 0.07, 1000.0))
				i.nuMat, i.tip = 0.25, Tip()
				for _ in i:
					pass
				self.assertEqual((i.nuMat, i.tip.shape), (0.25, 'perfect'))
				# channel computed from a stored one by a polynomial (e.g. raw codes): here depth doubled
				i.datafile.close()
				i = Indentation(fileName)                          # test 1, as the check below
				hMax = max(i.h)
				i.datafile.close()
				with h5py.File(fileName, 'r+') as fOut:
					fOut['post_test_analysis/com_github_micromechanics'].attrs['calibration'] = \
						json.dumps({'displacement': {'from': 'displacement', 'polynomial': [2.0, 0.0], 'unit': 'um'}})
				i = Indentation(fileName)
				self.assertAlmostEqual(max(i.h), 2*hMax)
			### END OF MAIN ###
			print('\n*** DONE WITH VERIFY ***')

		except:
			print('ERROR OCCURRED IN VERIFY TESTING\n'+ traceback.format_exc() )
			self.assertTrue(False,'Exception occurred')
		return

	def tearDown(self):
		return

if __name__ == '__main__':
	unittest.main()
