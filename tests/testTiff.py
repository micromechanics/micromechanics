#!/usr/bin/python3
import traceback
import unittest
from micromechanics.tif import Tif

class TestStringMethods(unittest.TestCase):
	def test_zeiss(self):
		try:
			### MAIN ###
			print('**PURPOSE**\nLoad a real Zeiss TIF file, enhances the image and adds a '
				  'scale bar. Its purpose is to catch changes in Zeiss TIF parsing, image '
				  'enhancement, bundled font handling, or scale-bar rendering behavior. ')
			i = Tif('examples/Zeiss/Zeiss.tif')
			self.assertEqual(i.meta['Date'], '15 Apr 2014')   # reference: 2014-04-15 14:28:23
			self.assertEqual(i.meta['Time'], '14:28:23')
			i.enhance()
			i.addScaleBar()
			i.plot(showDuration=3)
			### END OF MAIN ###
			print('\n*** DONE WITH VERIFY ***')
		except:
			print('ERROR OCCURRED IN VERIFY TESTING\n'+ traceback.format_exc() )
			self.assertTrue(False,'Exception occurred')
		return

	def test_fei(self):
		try:
			### MAIN ###
			print('**PURPOSE**\nLoad a real FEI TIF file, enhances the image and adds a '
				  'scale bar. Its purpose is to catch changes in TIF parsing, image '
				  'enhancement, bundled font handling, or scale-bar rendering behavior. ')
			i = Tif('examples/FEI/KBZ_REM_01.tif')
			i.enhance()
			i.addScaleBar()
			i.plot(showDuration=3)
			### END OF MAIN ###
			print('\n*** DONE WITH VERIFY ***')
		except:
			print('ERROR OCCURRED IN VERIFY TESTING\n'+ traceback.format_exc() )
			self.assertTrue(False,'Exception occurred')
		return


	def test_npve(self):
		try:
			### MAIN ###
			print('**PURPOSE**\nLoad a real NPVE TIF file, enhances the image and adds a '
				  'scale bar. Its purpose is to catch changes in TIF parsing, image '
				  'enhancement, bundled font handling, or scale-bar rendering behavior. ')
			i = Tif('examples/NPVE/Pearlite.tif')
			i.enhance()
			i.addScaleBar()
			i.plot(showDuration=3)
			### END OF MAIN ###
			print('\n*** DONE WITH VERIFY ***')
		except:
			print('ERROR OCCURRED IN VERIFY TESTING\n'+ traceback.format_exc() )
			self.assertTrue(False,'Exception occurred')
		return

	def test_zeiss_merlin(self):
		print('**PURPOSE**\nLoad Zeiss Merlin TIF files of two software versions; check date, time and the pixel size '
			  'given in um (latin-1 micro sign).')
		i = Tif('examples/Zeiss/WM30a01.tif')
		self.assertEqual((i.meta['Date'], i.meta['Time']), ('9 Apr 2026', '11:04:32'))
		self.assertAlmostEqual(i.pixelSize, 3.383)
		i = Tif('examples/Zeiss/WD86a04.tif')
		self.assertEqual((i.meta['Date'], i.meta['Time']), ('4 Aug 2026', '13:49:57'))
		self.assertAlmostEqual(i.pixelSize, 0.02233)
		i.enhance()
		i.addScaleBar()
		return

	def test_velox(self):
		print('**PURPOSE**\nLoad a ThermoFischer Velox TEM TIF file; check the xml metadata and the pixel size and '
			  'that enhancing and the scale bar work.')
		i = Tif('examples/FEI/FEI_Thermofischer_TEM.tif')
		self.assertEqual(i.producer, 'Velox')
		self.assertEqual(i.meta['Optics.AccelerationVoltage'], '200000')
		self.assertEqual(i.meta['Instrument.InstrumentModel'], 'Talos')
		self.assertIn('Optics.Apertures.C2.Diameter', i.meta)
		self.assertAlmostEqual(i.pixelSize, 2.6991819e-3)
		i.enhance()
		i.addScaleBar()
		return

	def tearDown(self):
		return

if __name__ == '__main__':
	unittest.main()
