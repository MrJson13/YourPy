from tqdm.autonotebook import tqdm
import time
import random

c_list = ["#00ff00", "RED", "GREEN", "YELLOW", "BLUE", "MAGENTA", "CYAN", "WHITE"]
random_c = random.choice(c_list)
items = range(5000)
for item in tqdm(items, colour=random_c, desc="进度条", total=len(items)):
    # 模拟长时间运行的任务
    time.sleep(0.001)