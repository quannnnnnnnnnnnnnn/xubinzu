import matplotlib.pyplot as plt
import os

# 解决matplotlib中文乱码
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
plt.rcParams["axes.unicode_minus"] = False

# 全局变量：存储垃圾数据 格式[[时段,垃圾类型,重量kg],...]
garbage_data = []
data_file = "垃圾投放原始数据.txt"

# 1. 初始化：读取已有历史数据，文件不存在则新建空文件
def load_data():
    global garbage_data
    if os.path.exists(data_file):
        with open(data_file, "r", encoding="utf-8") as f:
            lines = f.readlines()
            for line in lines:
                line = line.strip()
                if line:
                    t, g, w = line.split(",")
                    garbage_data.append([t, g, float(w)])
    else:
        open(data_file, "w", encoding="utf-8").close()

# 2. 录入新的垃圾投放数据
def add_data():
    print("=====录入课间垃圾投放数据=====")
    print("可选时段：1-大课间  2-午休后  3-放学前")
    time_map = {"1":"大课间","2":"午休后","3":"放学前"}
    t_choice = input("请输入投放时段编号：")
    time_period = time_map.get(t_choice, "大课间")

    print("垃圾类型：1-可回收 2-厨余垃圾 3-其他垃圾 4-有害垃圾")
    gar_map = {"1":"可回收","2":"厨余垃圾","3":"其他垃圾","4":"有害垃圾"}
    g_choice = input("请输入垃圾类型编号：")
    gar_type = gar_map.get(g_choice, "其他垃圾")

    weight = float(input("输入垃圾重量(kg)："))
    # 存入列表+写入文件保存
    garbage_data.append([time_period, gar_type, weight])
    with open(data_file, "a", encoding="utf-8") as f:
        f.write(f"{time_period},{gar_type},{weight}\n")
    print("✅数据录入完成并已保存！")

# 3. 查看全部原始数据
def show_all_data():
    print("\n=====全部垃圾投放原始数据=====")
    print(f"{'时段':<8}{'垃圾类型':<8}{'重量(kg)':<8}")
    for item in garbage_data:
        print(f"{item[0]:<8}{item[1]:<8}{item[2]:<8}")

# 4. 数据统计分析：计算各类垃圾总重、各时段总重
def data_statistic():
    gar_total = {"可回收":0,"厨余垃圾":0,"其他垃圾":0,"有害垃圾":0}
    time_total = {"大课间":0,"午休后":0,"放学前":0}
    for t,g,w in garbage_data:
        gar_total[g] += w
        time_total[t] += w
    total_all = sum(gar_total.values())
    print("\n=====统计分析结果=====")
    print("各类垃圾总重量：", gar_total)
    print("各课间时段垃圾总重量：", time_total)
    print(f"垃圾投放总重量：{total_all:.2f} kg")
    return gar_total, time_total

# 5. 可视化绘图：饼图(垃圾类型占比)+柱状图(各时段垃圾量)
def draw_chart(gar_stat, time_stat):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    # 左图：垃圾类型饼图
    gar_names = list(gar_stat.keys())
    gar_values = list(gar_stat.values())
    ax1.pie(gar_values, labels=gar_names, autopct="%.1f%%", startangle=90)
    ax1.set_title("校园课间各类垃圾投放占比饼图")

    # 右图：不同时段垃圾柱状图
    time_names = list(time_stat.keys())
    time_values = list(time_stat.values())
    ax2.bar(time_names, time_values, color=["#5cb85c","#f0ad4e","#d9534f"])
    ax2.set_title("不同课间时段垃圾投放总量柱状图")
    ax2.set_ylabel("垃圾总重量(kg)")
    plt.tight_layout()
    plt.savefig("垃圾可视化图表.png", dpi=300)
    plt.show()
    print("✅可视化图表已保存为：垃圾可视化图表.png")

# 6. 主菜单系统
def main():
    load_data()
    while True:
        print("\n========校园课间垃圾数据统计与可视化系统========")
        print("1. 录入垃圾投放数据")
        print("2. 查看全部原始投放数据")
        print("3. 垃圾数据统计分析")
        print("4. 生成可视化分析图表")
        print("0. 退出系统")
        choice = input("请输入功能编号：")
        if choice == "1":
            add_data()
        elif choice == "2":
            show_all_data()
        elif choice == "3":
            g_s, t_s = data_statistic()
        elif choice == "4":
            g_s, t_s = data_statistic()
            draw_chart(g_s, t_s)
        elif choice == "0":
            print("系统退出，项目数据已全部归档保存！")
            break
        else:
            print("输入编号无效，请重新选择")

# 程序入口运行
if __name__ == "__main__":
    main()
