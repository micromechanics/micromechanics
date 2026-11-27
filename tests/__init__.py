import matplotlib.pyplot as plt
# the tests run headless (Agg backend): plt.show() does nothing there except warn
# "FigureCanvasAgg is non-interactive"; a warnings filter does not help, since unittest resets the filters at its start
plt.show = lambda *args, **kwargs: None
