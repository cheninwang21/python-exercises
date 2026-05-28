#-*- coding:utf-8 -*-
# 引入文件操作库 sqlite3库 时间库
import os

import sqlite3

import time




# 定义初始化数据库故事情节的 kgvi 类
class kgvi:
    # 首次引入 kgvi 类时放入的参数
    def __init__(self, kmubt):
        self.kmubt = kmubt

    # 连接数据库,如果没有数据表就创建数据表,并插入数据,如果数据表存在,直接覆盖上次的数据
    def connect(self, kmubt):
        # 连接数据库
        xlthxw = sqlite3.connect(self.kmubt)
        cursor = xlthxw.cursor()

        # 获取所有表名
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        hxbx = cursor.fetchall()
        # 如果数据库为空创建数据库表
        if hxbx== '':
            xbdo.replace(cursor, xlthxw)
        # 如果数据库不为空直接覆盖原有数据
        else:
            xbdo.replace(cursor, xlthxw)

    # 插入或者覆盖数据库中各个表
    def replace(self, cursor, xlthxw):
        # 创建 hrruwx 表 内含有 kmio Name dodkdk 键
        cursor.execute('''CREATE TABLE IF NOT EXISTS hrruwx
                          (kmio INTEGER PRIMARY KEY AUTOINCREMENT, 
                           Name INTEGER NOT NULL, 
                           dodkdk INTEGER NOT NULL);''')

        # 创建 wzxw 表 内含有 kmio vgmmk igoqp qpqfa 键
        cursor.execute('''CREATE TABLE IF NOT EXISTS wzxw
                          (kmio INTEGER PRIMARY KEY AUTOINCREMENT, 
                           vgmmk INTEGER NOT NULL, 
                           igoqp INTEGER NOT NULL, 
                           qpqfa INTEGER NOT NULL);''')

        # 创建 rlsrs 表 内含有 kmio vgmmk igoqp qpqfa 键
        cursor.execute('''CREATE TABLE IF NOT EXISTS rlsrs
                          (kmio INTEGER PRIMARY KEY AUTOINCREMENT, 
                           vgmmk INTEGER NOT NULL, 
                           igoqp INTEGER NOT NULL, 
                           qpqfa INTEGER NOT NULL);''')

        # 创建 lrllr 表 内含有 kmio NAME UP ATTACK 键
        cursor.execute('''CREATE TABLE IF NOT EXISTS lrllr
                          (kmio INTEGER PRIMARY KEY AUTOINCREMENT, 
                           NAME INTEGER NOT NULL, 
                           UP INTEGER NOT NULL, 
                           ATTACK INTEGER NOT NULL);''')

        # 创建 xlxrh 表 内含有 kmio vgmmk 键
        cursor.execute('''CREATE TABLE IF NOT EXISTS xlxrh
                          (kmio INTEGER PRIMARY KEY AUTOINCREMENT, 
                           vgmmk INTEGER NOT NULL);''')

        # 如果为空，提示用户输入角色 name 和 age ，并插入 hrruwx 表
        name = input("请输入你的姓名：")
        age = input("请输入你的年龄：")
        tzruth = [(name, age)]
        cursor.executemany('INSERT OR REPLACE INTO hrruwx (kmio, NAME, dodkdk) VALUES (?, ?, ?)',
                           [(i, d[0], d[1]) for i, d in enumerate(tzruth)])

        # 插入 wzxw 表数据
        tzruth = [('马斯克是一家小公司的老板，因为市场变化而导致公司经营状况不佳。他需要做出选择，要么 ', '继续经营公司，寻找新的机会来挽救公司', '放弃公司，重新开始')]
        cursor.executemany('INSERT OR REPLACE INTO wzxw (kmio, vgmmk, igoqp, qpqfa) VALUES (?, ?, ?, ?)',
                           [(i, d[0].format(name,age), d[1], d[2]) for i, d in enumerate(tzruth)])

        # 插入 rlsrs 表数据
        tzruth = [('马斯克决定投入更多的时间和精力来重新规划公司的战略和方向。他通过与员工、客户和合作伙伴的交流，最终找到了一个新的商业模式。虽然起初很艰难，但公司逐渐恢复了盈利，马斯克也因此得到了更多的信心和认可。 马斯克选择了继续经营公司，但是在执行新的商业模式时，他遇到了很多的困难和挑战。他面临一个抉择： ', '坚持走下去', '改变策略'),

                ('马斯克意识到公司的经营已经到了一个不可逆转的程度，他决定放弃公司并重新开始。他认为，只要还有自己的能力和勇气，他总会有新的机会。于是，他开始了一段新的创业旅程，经历了很多困难和挑战，但最终取得了成功。', '', ''),

                ('马斯克意识到，要想取得成功，必须坚持自己的信念和决策，因此他决定坚持走下去，即使这意味着更多的困难和挑战。他投入了更多的精力和资源，最终克服了一系列的问题，公司开始逐渐稳定。后面因债务问题，公司倒闭，马斯克选择放弃公司，但是在重新开始的创业旅程中，他遇到了一些意想不到的问题。他会怎么面对 ', '勇敢面对', '放弃计划'),

                ('马斯克认识到自己的决策可能存在问题，所以他决定进行战略性的调整。他与员工和客户一起研究新的商业模式，并在市场上测试。经过多次试验和调整，马斯克找到了一个更加适合公司的商业模式，公司也因此开始逐渐恢复。', '', ''),

                ('马斯克意识到这是一种常见的问题，所以他毫不犹豫地面对挑战。他通过与其他创业者和投资者的交流，了解了更多的经验和知识，并重新制定了自己的计划。最终，他成功地克服了这些困难，并取得了新的成就，在创业的旅程中，马斯克遇到了一个投资人。他需要做出决定，是否接受投资人的资金。 。', '拒绝投资', '接受投资'),

                ('马斯克面对问题时，感到非常无助和沮丧。他认为自己的计划已经失败了，所以他选择了放弃。他感到自己已经失去了创业的勇气和信心，重新开始变得非常困难。最终，他回到了原来的工作岗位，过着平凡的生活。', '', ''),

                ('马斯克认为，接受投资人的资金会导致公司的控制权被削弱，也可能带来一些意想不到的问题。他决定自己寻找资金，并尝试实现公司的扩张和创新。虽然这很艰难，但马斯克坚信自己的能力和决策，最终实现了公司的成功。', '', ''),

                ('马斯克看到了这笔资金的潜力，以及它能为他的公司带来的改变。他决定接受这位投资人的资金，并将其投入到公司的扩张和创新中。这笔资金的到来，让公司有了更多的机会和资源，马斯克也因此得到了更多的信任和支持。 在公司开始盈利之后，马斯克需要做出决定，是否扩大公司的规模并增加员工。 ', '\n扩大规模', '保持原状'),

                ('马斯克相信，公司在当前的市场环境下，有足够的机会和潜力。他决定扩大公司的规模，并增加员工的数量。这样可以增加公司的生产力和效率，也可以扩大公司的市场份额。虽然这可能会带来一些新的挑战和问题，但马斯克相信，这是公司发展的必经之路。在上市之前，面临经济危机，他该怎么办', '与经济危机斗争但做好后路打算', '决战到底'),

                ('马斯克认为，公司当前的规模和员工数量已经足够应对市场的变化和挑战。他决定保持公司的原状，并继续巩固公司的核心竞争力。这样可以保持公司的稳定和盈利，也可以为未来的发展留下更多的机会和资源。', '与经济危机斗争但做好后路打算', '决战到底')]

        cursor.executemany('INSERT OR REPLACE INTO rlsrs (kmio, vgmmk, igoqp, qpqfa) VALUES (?, ?, ?, ?)',
                           [(i, d[0], d[1], d[2]) for i, d in enumerate(tzruth)])

        # 插入 lrllr 表数据
        tzruth = [('经济危机', 100, 15),
                ('经济危机', 100, 8),
                ('马斯克的公司', 80, 10),
                ('马斯克的公司', 80, 10)]
        cursor.executemany('INSERT OR REPLACE INTO lrllr (kmio, NAME, UP, ATTACK) VALUES (?, ?, ?, ?)',
                           [(i, d[0], d[1], d[2]) for i, d in enumerate(tzruth)])

        # 插入 xlxrh 表数据
        tzruth = [('无论怎么努力，失败的阴霾扑面而来，亏损过多，回血不足，终将倒闭，，，，'),('勉强还能生存下来，生死时间留下来，，'),('不屈的战斗下，马斯克的公司横空出世，上市了美股，顺利解决亏损问题，他也成为一个令人敬仰的成功企业家'),('勉强还能生存下来，生死时间留下来，，')]
        cursor.executemany('INSERT OR REPLACE INTO xlxrh (kmio, vgmmk) VALUES (?, ?)',
                           [(i, d) for i, d in enumerate(tzruth)])


        # 提交更改并关闭连接
        xlthxw.commit()
        xlthxw.close()


# 定义文字逐个打印的类
class bbxhu:
    # 首次引入此类时放入的参数
    def __init__(self, zbxtkn):
        self.zbxtkn = zbxtkn

    # 逐个字输出的主体功能函数
    def bbxhu(self, text):
        # 逐个字打印按照时间间隔
        for x in range(len(text)):
            time.sleep(self.zbxtkn)
            print(text[x], end="")
        print()


# 定义一个输出用户选择的类,对用户的选择和结局进行输出
class htutu:
    # 引入文字打印输出的间隔
    def __init__(self, zbxtkn):
        self.zbxtkn = zbxtkn

    # 根据用户输入的选项进行下一步
    def htutu(self, uxls, lrmnj, ngdvkd, ikkol):
        # 读取用户输入的选择
        if uxls == '' or lrmnj == '':
            print(end="")
        else:
            # 提示用户输入选择,赋值给变量
            name = hzbtwz(uxls, lrmnj)
            if name == 'A' or name == 'a':
                # for循环打印输出用户第一次选择A选项导向的结果
                for x in range(len(ngdvkd)):
                    time.sleep(self.zbxtkn)
                    # end=""用于打印每一个字而不会换行
                    print(ngdvkd[x], end="")
                # 用来换行
                print()
                # 返回用户选项
                return name
            elif name == 'B' or name == 'b':
                # for循环打印输出用户第一次选择A选项导向的结果
                for x in range(len(ikkol)):
                    time.sleep(self.zbxtkn)
                    print(ikkol[x], end="")
                # 返回用户选项
                return name
            else:
                # 用户输入的结果不合规范返回不合规范的值
                print("输入错误!请重新输入你的决定\n")
                return 'error'


# 定义一个战斗类,把用户和妖怪战斗进行输出计算
class lxhu:
    def __init__(self, zbxtkn):
        self.zbxtkn = zbxtkn

    # 定义函数用来打印战斗情况
    # 敌人 敌人血量 敌人攻击力 马斯克的公司 自己血量 自己攻击力
    def lxhu(self, mvkgov, eqeaee, ccyaa, kjma, faef, cjngvk, xlwux, swuxwb, bxtwx, zwtz):
        # 循环方式打印战投
        while True:
            # 让生命值循环减去一个攻击值模拟真实对战的情况
            eqeaee -= cjngvk
            print()
            # 引用输出类的输出函数给用户提示
            bxxbjx.bbxhu("{}恢复了{},造成{}点复原,经济危机还有{}年恢复".format(kjma, mvkgov, cjngvk, eqeaee))
            faef -= ccyaa
            bxxbjx.bbxhu("{}打击了{},造成{}点亏损,马斯克的公司还剩余{}年寿命".format(mvkgov, kjma, ccyaa, faef))
            # 根据敌人和用户的生命值进行判断并返回结果
            if faef <= 0 and eqeaee > 0:
                # 如果你的生命值低于等于0而对方大于0的时候
                return uhbw.end(xlwux)
            if faef <= 0 and eqeaee <= 0:
                # 如果你的生命值低于等于0对方也低于等于0的时候
                return uhbw.end(swuxwb)
            if eqeaee <= 0 and faef > 0:
                # 如果你的生命值大于0而对方低于等于0的时候
                return uhbw.end(bxtwx)
            if eqeaee <= 0 and faef <= 0:
                # 如果你的生命值低于等于0对方也低于等于0的时候
                return uhbw.end(zwtz)


# 定义一个结局类根据传入的参数输出不同的结果
class end:
    def __init__(self, zbxtkn):
        self.zbxtkn = zbxtkn

    # 打印结局
    def end(self, text):
        return text


# 指定数据库文件名
kmubt = 'ikivk.db'

# 把所有的类全部初始化把数据库路径
# 以及各个逐字输出的时间设定好文字输出的时间间隔都是0.1秒
xbdo = kgvi(kmubt)
bxxbjx = bbxhu(0.1)
cfakni = htutu(0.1)
efaaa = lxhu(0.1)
uhbw = end(0.1)


# 定义引入背景函数
def wzxw(text):
    bxxbjx.bbxhu(text)


# 剧情进展 xbxszs 函数
def xbxszs(uxls, lrmnj, ngdvkd, ikkol):
    return cfakni.htutu(uxls, lrmnj, ngdvkd, ikkol)


# 判断指令输入是否正确
def hzbtwz(uxls, lrmnj):
    # 死循环当输入正确指令的时候才返回结果
    while True:
        command = input("【A】.{}\t\t\t【B】.{}\t\t\n请选择:".format(uxls, lrmnj)).strip()
        if command in ["a", "A", "b", "B"]:
            return command
        else:
            print("输入指令错误，请重新输入！")


# 定义主函数
if __name__ == '__main__':
    # 判断数据库文件是否存在
    if not os.path.exists(kmubt):
        # 如果数据库不存在就建立初始化数据库
        xbdo.connect(kmubt)
        print("初始化成功，重启系统生效！")
    else:
        # 连接数据库并进行操作
        xlthxw = sqlite3.connect(kmubt)
        # 依次把各个数据表的内容赋值给变量
        cursor = xlthxw.execute("SELECT * FROM hrruwx")
        hrruwx = cursor.fetchone()
        cursor = xlthxw.execute("SELECT * FROM wzxw")
        back = cursor.fetchall()
        cursor = xlthxw.execute("SELECT * FROM rlsrs")
        rlsrs = cursor.fetchall()
        cursor = xlthxw.execute("SELECT * FROM lrllr")
        lrllr = cursor.fetchall()
        cursor = xlthxw.execute("SELECT * FROM xlxrh")
        xlxrh = cursor.fetchall()

        # 输出打印背景故事
        wzxw(back[0][1])
        # 死循环让皆灭一直保持状态
        while True:
            # 第一个分支
            first = xbxszs(back[0][2], back[0][3], rlsrs[0][1], rlsrs[1][1])
            # 做出选择如果选择快速结束就跳出循环快速结束了
            if first == 'b' or first == 'B':
                break
            # 之后都是反复以上的逻辑
            second = xbxszs(rlsrs[0][2], rlsrs[0][3], rlsrs[2][1], rlsrs[3][1])
            if second == 'b' or second == 'B':
                break
            third = xbxszs(rlsrs[2][2], rlsrs[2][3], rlsrs[4][1], rlsrs[5][1])
            if third == 'b' or third == 'B':
                break
            fourth = xbxszs(rlsrs[4][2], rlsrs[4][3], rlsrs[6][1], rlsrs[7][1])
            if fourth == 'a' or fourth == 'A':
                break
            fifth = xbxszs(rlsrs[7][2], rlsrs[7][3], rlsrs[8][1], rlsrs[9][1])
            if fifth == 'b' or fourth == 'B':
                break
            sixth = xbxszs(rlsrs[8][2], rlsrs[8][3], rlsrs[9][2], rlsrs[9][3])
            # 当进行到最后一个环节时也迎来了高潮
            if sixth == 'a' or sixth == 'A':
                # 进行下一步
                # 引用战斗函数模拟对战
                # 敌人 敌人血量 敌人攻击 马斯克的公司 自己血量 自己攻击
                seventh = efaaa.lxhu(lrllr[1][1], lrllr[1][2], lrllr[1][3], lrllr[2][1], lrllr[2][2], lrllr[2][3], xlxrh[0][1], xlxrh[1][1], xlxrh[2][1], xlxrh[3][1])
                bxxbjx.bbxhu(seventh)
                break
            elif sixth == 'b' or sixth == 'B':
                # 进行下一步
                # 引用战斗函数模拟对战
                seventh = efaaa.lxhu(lrllr[0][1], lrllr[0][2], lrllr[0][3], lrllr[2][1], lrllr[2][2], lrllr[2][3], xlxrh[0][1], xlxrh[1][1], xlxrh[2][1], xlxrh[3][1])
                bxxbjx.bbxhu(seventh)
                break
            else:
                print("输入错误!请重新输入")
