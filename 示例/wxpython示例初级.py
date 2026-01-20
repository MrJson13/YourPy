#!/usr/bin/env python #这行在其它的操作系统上将被忽略。但是包含它可以实现代码的跨平台，如linux和unix等操作系统上。

"""Hello, wxPython! program.""" #这是文档字符串，当模块中的第一句是字符串的时候，这个字符串就成了该模块的文档字符串并存储
#访问文档字符串：
# import spare
# print spare.__doc__

import wx

class Frame(wx.Frame):   #2 wx.Frame子类
    def __init__(self):
        wx.Frame.__init__(self, None, -1, "My Frame", size=(300, 300))
        panel = wx.Panel(self, -1)
        panel.Bind(wx.EVT_MOTION,  self.OnMove)
        button = wx.Button(panel, label="ClickMe", pos=(125, 50),
                size=(100, 50)) #将按钮添加到画板
        self.Bind(wx.EVT_BUTTON, self.OnCloseMe, button)
        wx.StaticText(panel, -1, "Pos:", pos=(10, 12))        
        self.posCtrl = wx.TextCtrl(panel, -1, "", pos=(40, 10))

    def OnCloseMe(self, event):
        #消息对话框
        dlg = wx.MessageDialog(None, 'Is this the coolest thing ever!',
                      'MessageDialog', wx.YES_NO | wx.ICON_QUESTION)
        result = dlg.ShowModal()
        if result == wx.ID_YES:
            print(result)
        dlg.Destroy()
        #文本对话框
        dlg = wx.TextEntryDialog(None, "Who is buried in Grant's tomb?",
        'A Question', 'Cary Grant')
        if dlg.ShowModal() == wx.ID_OK:
            response = dlg.GetValue() # SetValue可以设置值
            print(response)
        #列表选择框
        dlg = wx.SingleChoiceDialog(None,
        'What version of Python are you using?',
        'Single Choice',
        ['1.5.2', '2.0', '2.1.3', '2.2', '2.3.1'])
        if dlg.ShowModal() == wx.ID_OK:
            response = dlg.GetStringSelection()
            print(response)

    def OnMove(self, event):
            pos = event.GetPosition()
            self.posCtrl.SetValue("%s, %s" % (pos.x, pos.y))

def main():  #7
    app = wx.PySimpleApp()
    frame=Frame()
    frame.Show()
    app.MainLoop()

if __name__ == '__main__':
     main()
#2 定义一个wx.Frame的子类，以便我们更容量控制框架的内容和外观。

#3 给我们的框架的构造器增加一个图像参数。这个值通过我们的应用程序类在创建一个框架的实例时提供。同样，我们可以传递必要的值给wx.Frame.__init__()

#4 我们将用wx.StaticBitmap控件来显示这个图像，它要求一个位图。所以我们转换图像到位图。我们也使用图像的宽度和高度创建一个size元组。这个size元组被提供给wx.Frame.__init__()调用，以便于框架的尺寸匹配位图尺寸。

#5 定义一个带有OnInit()方法的wx.App的子类，这是wxPython应用程序最基本的要求。

#6 我们使用与hello.py在同一目录下的名为wxPython.jpg的文件创建了一个图像对象。

#7main()函数创建一个应用程序的实例并启动wxPython的事件循环。