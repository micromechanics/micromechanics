#!/usr/bin/python3
import traceback
import unittest
import numpy as np
from micromechanics.indentation import Indentation

class TestStringMethods(unittest.TestCase):
	def test_main(self):
		try:
			### MAIN ###
			print('**PURPOSE**\nidentifyLoadHoldUnload keeps an empty placeholder [] for a cycle it could not identify '
				  '(after a valid one). The unloading stiffness must skip it instead of crashing, and give the same '
				  'result as without the placeholder.')
			i = Indentation('examples/FischerScope/N1_1.hdf5')
			i.analyse()
			self.assertTrue(len(i.iLHU) > 0)
			reference = i.stiffnessFromUnloading(i.p, i.h)[0]
			i.iLHU = i.iLHU[:1] + [[]] + i.iLHU[1:]
			withPlaceholder = i.stiffnessFromUnloading(i.p, i.h)[0]
			self.assertTrue(np.allclose(reference, withPlaceholder), f'{reference} != {withPlaceholder}')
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
