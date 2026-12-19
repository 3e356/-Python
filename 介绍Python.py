#这是一段Python基础代码和符号的介绍,只有C1和C2的内容,花费我了10days(可能会遗落一些,因为我是小学生,没什么时间)
#Python最全的教程
for i in range(5):
    print('符号必须是英文的！！！！！')
    print('而且必须把大小写认清！！！！！要不然影响运行效果或报错！！！！！实在不行,就在变量末尾加.lower()例子:p = p.lower')
print('打双引号的就是这个代码中文名,仅限介绍')
p = input('请输入代码...')
code = ['print','input','int','if','elif','else','for','while','import','len','del','exit']
Symbol = ['"',"'",'.',',','==','=','{}','[]','()',':','#','>=','<=','!=']
#print介绍
if p == code[0]:
    print(code[0],)
    print('是一个可以"打印"东西的代码。必须要带括号和双引号才能打印未定义的东西,变量可以不用双引号.')
    #例子
    print('b = "测试"')
    print('print(b)')
    elif p == code[1]
    print(code[1],)
    print('是可以直接变成一个类似自由打字的"输入"框。可以跟if,elif和else配合检测输入框的内容,回车就能打印:;int还可以转化类型.')
    #例子
    print('w = input("请输入内容:")')
    print('if w == "内容":')
    print('print("内容")')
elif p == code[2]:
    print(code[2],)
    print('是一个可以转换类型的代码。可以把任何类型转化成int(数字类型)类型,能做加减乘除,只需要把转化目标放进括号里,就可以了.')
    #例子
    print('int(input:())可以把输入的内容转换成int类型.')
elif p == code[3]:
    print(code[3],)
    print('是一个可以判断内容是否符合的代码。与elif,else是"好兄弟",注意:一定一定要在末尾加:!!!,下一行要加缩进!!!')
    #例子
    print('if b == "测试":')
    print('    print("测试")')
elif p == code[4]:
    print(code[4],)
    print('是一个跟if一样的"好兄弟",为什么说它是好兄弟?因为elif必须在if后面,不能单独使用,并且语法都一样.')
    #例子
    print('if b == "测试":')
    print('    print(666)')
    print('elif b == "888":')
    print('    print(888)')
elif p == code[6]:
    print(code[6],)
    print('是一个用来"循环/重复做事"的代码。in 后面可以跟 range(...) 控制次数，也可以跟列表/数据一个个拿出来处理！记得加:和缩进.')
    #例子
    print('for i in range(5):')
    print('    print(i)')
elif p == 'def':
    print('def',)
    print('是一个用来"定义函数"(自己造一个可重复用的小工具)的代码。写完后只要喊出它的名字就能调用！注意末尾加:，函数体要加缩进。')
    #例子
    print('def say_hi():')
    print('    print("你好呀！")')
    print('say_hi()  # 这样就会打印出"你好呀！"')
elif p == 'len':
    print('len',)
    print('是一个用来"统计长度/个数"的代码。把文字、列表放进括号里，就能算出有几个字或几个元素。')
    #例子
    print('name = "小明"')
    print('print(len(name))  # 输出 2')
elif p == code[8]:
    print(code[8],)
    print('是一个用来"导入/借用现成工具"的代码。不用自己从头写，直接请现成的工具箱来帮忙，省时省力！')
    #例子
    print('import random')
    print('print(random.randint(1, 10))  # 随机输出 1 到 10 之间的一个整数')
elif p == code[5]:
    print(code[5],)
    print('是一个跟elif,if是"好兄弟"的代码。不过语法不同,不用写条件,意思是"否则",也要跟在if或elif后面.')
    #例子
    print('if b == "555":')
    print('    print("222")')
    print('else:')
    print('    print("888")')
elif p == code[7]:
    print(code[7],)
    print('是一个用来"当条件成立就一直循环"的代码。只要条件还满足，就会反复执行里面的内容！注意末尾加:、要加缩进，还要记得让条件能停下来，不然会变成死循环。')
    #例子
    print('count = 1')
    print('while count <= 3:')
    print('    print(count)')
    print('    count = count + 1')
elif p == Symbol[0]:  # '"'
    print(Symbol[0],)
    print('是"双引号"，用来把文字包起来变成字符串。里面可以放单引号或变量名当普通文字打印。')
    #例子
    print('print("你好，Python！")')
elif p == Symbol[1]:  # "'"
    print(Symbol[1],)
    print('是"单引号"，和双引号一样用来包文字成字符串。写代码时单双引号成对配好就行，别混着乱套。')
    #例子
    print("print('单引号也很好用')")
elif p == Symbol[2]:  # '.'
    print(Symbol[2],)
    print('是"点号"，常用来调用里面的工具或方法，比如在变量后面加 .lower()，或在模块名后面加工具名。')
    #例子
    print('name = "ABC"')
    print('print(name.lower())  # 输出 abc')
elif p == Symbol[3]:  # ','
    print(Symbol[3],)
    print('是"逗号"，用来把多个东西隔开，比如列表里的元素、print 里同时打印的多个内容。')
    #例子
    print('print("苹果", "香蕉", "橙子")')
elif p == Symbol[4]:  # '=='
    print(Symbol[4],)
    print('是"等于判断"符号，用来看看左边和右边是不是一样。注意和单个 = 区分开哦！')
    #例子
    print('print(5 == 5)  # 输出 True')
elif p == Symbol[5]:  # '='
    print(Symbol[5],)
    print('是"赋值"符号，用来把右边的内容放进左边的变量里，不是数学里的等于哦。')
    #例子
    print('x = 10')
    print('print(x)')
elif p == Symbol[6]:  # '{}'
    print(Symbol[6],)
    print('是"花括号"，在 Python 里常用来表示字典（存成对的"钥匙: 值"）或集合。')
    #例子
    print('score = {"语文": 95, "数学": 98}')
    print('print(score["数学"])')
elif p == Symbol[7]:  # '[]'
    print(Symbol[7],)
    print('是"方括号"，最常见的是用来做列表（比如你写的 code = [...]），也可以按位置取出里面的元素。')
    #例子
    print('fruits = ["苹果", "梨"]')
    print('print(fruits[0])  # 输出 苹果')
elif p == Symbol[8]:  # '()'
    print(Symbol[8],)
    print('是"圆括号"，给函数传东西（比如 print(...)）或者决定算式的先后顺序时都会用到。')
    #例子
    print('print((2 + 3) * 4)')
elif p == Symbol[9]:  # ':'
    print(Symbol[9],)
    print('是"冒号"，if、elif、else、for、while、def 等结构结尾都要加它，下一行记得缩进！')
    #例子
    print('if True:')
    print('    print("冒号下面要缩进")')
elif p == Symbol[10]:  # '#'
    print(Symbol[10],)
    print('是"井号/注释符"，# 后面的内容 Python 不会当成代码运行，专门用来写说明给人类看。')
    #例子
    print('# 这一行是注释，不会运行')
    print('print("这行才会运行")')
elif p == Symbol[11]:  # '>='
    print(Symbol[11],)
    print('是"大于等于"符号，用来比较大小，左边比右边大或者一样大时成立。')
    #例子
    print('score = 60')
    print('print(score >= 60)  # 输出 True')
elif p == Symbol[12]:  # '<='
    print(Symbol[12],)
    print('是"小于等于"符号，用来比较大小，左边比右边小或者一样大时成立。')
    #例子
    print('age = 10')
    print('print(age <= 12)  # 输出 True')
elif p == Symbol[13]:  # '!='
    print(Symbol[13],)
    print('是"不等于"符号，用来判断左边和右边是不是不一样，不一样时成立。')
    #例子
    print('print(3 != 5)  # 输出 True')
elif p == code[11]:  # 'exit'
    print(code[11],)
    print('是一个用来"退出/结束整个程序"的代码。后面一般要加括号 exit()，运行到它就会直接停下整个脚本，和只跳出循环的 break 不一样哦！')
    #例子
    print('ans = input("输入 exit 退出：")')
    print('if ans == "exit":')
    print('    exit()')
else:
    print('暂时没有收入这个代码喔')
#你看到了这里?
