import wx

class MyFrame(wx.Frame):
    def __init__(self, parent, title):
        super(MyFrame, self).__init__(parent, title=title, size=(300, 200))
        
        # 创建面板
        panel = wx.Panel(self)
        
        # 创建一个垂直布局管理器
        vbox = wx.BoxSizer(wx.VERTICAL)
        
        # 创建一个按钮
        self.button = wx.Button(panel, label='显示列表数据')
        self.button.Bind(wx.EVT_BUTTON, self.on_button_click)
        vbox.Add(self.button, flag=wx.ALIGN_CENTER | wx.TOP, border=10)
        
        # 创建一个列表框
        self.listbox = wx.ListBox(panel)
        vbox.Add(self.listbox, proportion=1, flag=wx.EXPAND | wx.ALL, border=10)
        
        # 设置面板的布局
        panel.SetSizer(vbox)
        
    def on_button_click(self, event):
        # 点击按钮时要显示的数据
        data = ['Item 1', 'Item 2', 'Item 3', 'Item 4', 'Item 5']
        
        # 将数据添加到列表框
        self.listbox.Clear()
        for item in data:
            self.listbox.Append(item)

class MyApp(wx.App):
    def OnInit(self):
        frame = MyFrame(None, title='wxPython 示例')
        frame.Show()
        return True

if __name__ == '__main__':
    app = MyApp()
    app.MainLoop()
