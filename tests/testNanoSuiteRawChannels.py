#!/usr/bin/python3
import tempfile
import traceback
import unittest
from pathlib import Path
import h5py
import numpy as np
from micromechanics.indentation import Indentation

class TestStringMethods(unittest.TestCase):
	def test_main(self):
		try:
			### MAIN ###
			print('**PURPOSE**\nNanoSuite .mss tests with raw channels only: the reader computes load on sample, '
				  'displacement into surface and time on sample as NanoSuite does (support spring, frame stiffness, drift, '
				  'surface 3 rows before the end of segment 0). Synthetic raw channels from known load and depth.')
			n, surface = 400, 47                                 # approach rows 0..50, surface 3 rows before its end
			time = 100. + 0.2*np.arange(n)
			load = np.r_[np.zeros(surface), np.linspace(0, 1.5e-3, 200), np.linspace(1.5e-3, 0, n-surface-200)]   # kgf
			depth = 1e-4*np.sqrt(load/1.5e-3)                      # mm
			spring, frame, drift = 0.0087, 530., 2e-9               # kgf/mm, kgf/mm, mm/s
			rawDisp = depth + load/frame + drift*(time-time[surface]) - 0.002
			rawLoad = load + spring*rawDisp - 0.0124
			with tempfile.TemporaryDirectory() as tmp:
				fileName = str(Path(tmp)/'raw.hdf5')
				with h5py.File(fileName, 'w') as fOut:
					fOut.attrs.update({'uri': 'https://github.com/micromechanics/tools/blob/main/mss2hdf.py', 'version': '2.0'})
					fOut.create_group('instrument')
					test = fOut.create_group('test_1')
					test.attrs['drift_rate'] = drift
					data = test.create_group('data')
					for name, values in (('raw_load', rawLoad), ('raw_displacement', rawDisp), ('raw_time', time),
										 ('raw_column', np.full(n, spring)), ('raw_frame', np.full(n, frame)),
										 ('segment_index', (np.arange(n) >= surface+4).astype(float))):
						data[name] = values
				i = Indentation(fileName, output={'verbose': 0})
				branch = dict(i.datafile['test_1/data'])
				i.calculateChannels(branch)
				self.assertTrue(np.all(np.isnan(branch['load_on_sample'][:surface])))
				self.assertTrue(np.allclose(branch['load_on_sample'][surface:], load[surface:], atol=1e-12))
				self.assertTrue(np.allclose(branch['displacement_into_surface'][surface:], depth[surface:], atol=1e-12))
				self.assertTrue(np.allclose(branch['time_on_sample'][surface:], time[surface:]-time[surface]))
				self.assertEqual(i.surface['test_1']['surfaceIdxRaw'], surface)  # row of /test_1/data
				self.assertEqual(i.surface['test_1']['surfaceIdx'], 0)           # rows before the surface: NaN, removed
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
