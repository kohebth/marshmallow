import wx
import pcbnew
from pcbnew import ActionPlugin

class SliderDialog(wx.Dialog):
    def __init__(self, parent):
        super().__init__(parent, title="Parameter Slider", size=(300, 150))

        self.value = 50  # Default slider value

        panel = wx.Panel(self)
        vbox = wx.BoxSizer(wx.VERTICAL)

        self.slider = wx.Slider(panel, value=self.value, minValue=0, maxValue=100, style=wx.SL_HORIZONTAL)
        self.text = wx.StaticText(panel, label=f"Value: {self.value}")

        self.slider.Bind(wx.EVT_SLIDER, self.on_slide)

        vbox.Add(self.text, flag=wx.ALIGN_CENTER | wx.TOP, border=10)
        vbox.Add(self.slider, flag=wx.EXPAND | wx.ALL, border=10)

        panel.SetSizer(vbox)

    def on_slide(self, event):
        self.value = self.slider.GetValue()
        self.text.SetLabel(f"Value: {self.value}")
        print(f"Slider value: {self.value}")  # Debugging output

class SliderPlugin(ActionPlugin):
    def __init__(self):
        super().__init__()
        self.name = "Parameter Slider"
        self.category = "Custom Tools"
        self.description = "A plugin to adjust a parameter with a slider"

    def Run(self):
        frame = wx.Frame(None, title="KiCad Plugin")
        dlg = SliderDialog(frame)
        dlg.ShowModal()
        dlg.Destroy()

SliderPlugin().register()
