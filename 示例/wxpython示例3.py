import wx
import json

# 示例 JSON 数据
students_json = '''
[
    {"name": "Alice Maje Hash Tangulus", "age": 20, "major": "Computer Science"},
    {"name": "Bob shshi hagutant", "age": 22, "major": "Mathematics"},
    {"name": "Charlie", "age": 21, "major": "Physics"},
    {"name": "David", "age": 23, "major": "Biology"},
    {"name": "Eve", "age": 20, "major": "Chemistry"}
]
'''

# 将 JSON 数据解析为 Python 对象
students_data = json.loads(students_json)

class MyFrame(wx.Frame):
    def __init__(self, parent, title):
        super(MyFrame, self).__init__(parent, title=title, size=(1600, 800))
        
        # 创建面板
        panel = wx.Panel(self)
        
        # 创建一个垂直布局管理器
        vbox = wx.BoxSizer(wx.VERTICAL)
        
        # 创建一个水平布局管理器用于文本输入框和按钮
        hbox = wx.BoxSizer(wx.HORIZONTAL)
        
        # 创建文本输入框
        self.text_ctrl = wx.TextCtrl(panel)
        hbox.Add(self.text_ctrl, proportion=1, flag=wx.EXPAND | wx.RIGHT, border=5)
        
        # 创建按钮
        self.button = wx.Button(panel, label='查询')
        self.button.Bind(wx.EVT_BUTTON, self.on_button_click)
        hbox.Add(self.button, flag=wx.ALIGN_CENTER)
        
        # 将水平布局添加到垂直布局中
        vbox.Add(hbox, flag=wx.EXPAND | wx.ALL, border=10)
        
        # 创建列表框
        self.listbox = wx.ListBox(panel)
        vbox.Add(self.listbox, proportion=1, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.BOTTOM, border=10)
        
        # 设置面板的布局
        panel.SetSizer(vbox)
        
    def on_button_click(self, event):
        # 获取文本输入框中的内容
        query = self.text_ctrl.GetValue().lower()
        
        # 根据查询内容过滤学生数据
        results = [f"{student['name']} - Age: {student['age']}, Major: {student['major']}"
                   for student in students_data if query in student['name'].lower()]
        
        # 将结果添加到列表框
        self.listbox.Clear()
        for result in results:
            self.listbox.Append(result)

class MyApp(wx.App):
    def OnInit(self):
        frame = MyFrame(None, title='学生信息查询')
        frame.Show()
        return True

if __name__ == '__main__':
    app = MyApp()
    app.MainLoop()