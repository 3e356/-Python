#这是一段Python基础代码和符号的介绍,只有C1和C2的内容,花费我了10days(可能会遗落一些,因为我是小学生,没什么时间)
#Python最全的教程
print('已更新到v11.0-beta!网址:https://github.com/3e356/-Python 点击前往下载最新版')
for i in range(5):
    print('符号必须是英文的！！！！！')
    print('而且必须把大小写认清！！！！！要不然影响运行效果或报错！！！！！实在不行,就在变量末尾加.lower()例子:p = p.lower()')
print('打双引号的就是这个代码中文名,仅限介绍')
p = input('请输入代码...')
code = ['print','input','int','if','elif','else','for','while','import','len','def','break','exit','continue','return','pass']#这里我时间不足,不填了
Symbol = ['"',"'",'.',',','==','=','{}','[]','()',':','#','>=','<=','!=']
#code介绍
if p == code[0]:
    print(code[0],)
    print('是一个可以"打印"东西的代码。必须要带括号和双引号才能打印未定义的东西,变量可以不用双引号.')
    #例子
    print('b = "测试"')
    print('print(b)')
elif p == code[1]:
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
#symbol介绍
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
elif p == code[11]:  # 'break'
    print(code[11],)
    print('是一个用来"提前跳出循环"的代码，就像循环里的紧急刹车！只要碰到 break，就会立刻结束当前的 for 或 while 循环。')
    #例子
    print('for i in range(10):')
    print('    if i == 3:')
    print('        break')
    print('    print(i)  # 只会打印 0, 1, 2，到了 3 就停下啦')
elif p == code[12]:  # 'exit'
    print(code[12],)
    print('是一个用来"退出/结束整个程序"的代码。后面一般要加括号 exit()，运行到它就会直接停下整个脚本，和只跳出循环的 break 不一样哦！')
    #例子
    print('ans = input("输入 exit 退出：")')
    print('if ans == "exit":')
    print('    exit()')
elif p == 'continue':
    print('continue',)
    print('是一个用来"跳过这一次循环，直接进入下一次"的代码。和直接停掉整个循环的 break 不一样哦！')
    #例子
    print('for i in range(5):')
    print('    if i == 2:')
    print('        continue')
    print('    print(i)  # 会跳过 2，打印 0, 1, 3, 4')
elif p == 'return':
    print('return',)
    print('是一个用来在函数里"返回结果"的代码。函数算完东西后用 return 把结果交出去，外面才能接住再用。')
    #例子
    print('def add(a, b):')
    print('    return a + b')
    print('print(add(3, 5))  # 输出 8')
elif p == 'pass':
    print('pass',)
    print('是一个"什么都不做、先占个位子"的代码。写结构时还没想好里面写啥，放个 pass 就不会报错。')
    #例子
    print('if True:')
    print('    pass  # 先占个位，以后再补')
elif p == 'True' or p == 'False':
    print('True / False',)
    print('是布尔值，代表"真(成立)"和"假(不成立)"。注意首字母一定要大写，不然 Python 会当成变量名哦！')
    #例子
    print('is_ok = True')
    print('print(10 > 5)  # 输出 True')
elif p == 'and' or p == 'or' or p == 'not':
    print('and / or / not',)
    print('是逻辑连接词：and 表示"同时满足"，or 表示"满足其中一个就行"，not 表示"反过来"。')
    #例子
    print('age = 11')
    print('print(age >= 10 and age <= 12)  # 输出 True')
elif p == '+' or p == '-' or p == '*' or p == '/':
    print('+ - * /',)
    print('是基础算术符号：+ 加、- 减、* 乘、/ 除。除法 / 算出来的结果通常是带小数点的浮点数。')
    #例子
    print('print(7 / 2)   # 输出 3.5')
    print('print(7 // 2)  # 整除，输出 3')
elif p == 'error':
    print('error',)
    print('写代码遇到红色报错别慌！先看最后一行错误类型，再看提示的第几行，重点查冒号、缩进、引号和拼写。')
    #例子
    print('# 常见原因：忘记加 : 、缩进不对齐、或者变量名打错字')
    print('print("先看报错行号，再往上找一两行")')
elif p == 'list' or p == '列表':
    print('list',)
    print('是用 [] 包起来的一串数据，可以按位置编号（从 0 开始数）取出或修改里面的东西。')
    #例子
    print('nums = [10, 20, 30]')
    print('print(nums[0])  # 输出 10')
elif p == 'dict' or p == '字典':
    print('dict',)
    print('是用 {} 包起来的"钥匙: 值"成对数据，适合按名字快速查对应的内容。')
    #例子
    print('info = {"名字": "小明", "等级": 10}')
    print('print(info["名字"])  # 输出 小明')
elif p == 'range':
    print('range',)
    print('是用来生成一串连续数字的好帮手，常和 for 一起控制循环次数。默认从 0 开始，不包含结尾那个数。')
    #例子
    print('for i in range(3):')
    print('    print(i)  # 会输出 0, 1, 2')
elif p == 'type':
    print('type',)
    print('是用来"查看数据类型"的工具，搞不清变量是文字、整数还是列表时，用 type() 一眼就能看出来！')
    #例子
    print('x = "123"')
    print('print(type(x))  # 输出 <class \'str\'>')
elif p == 'str':
    print('str',)
    print('是用来"转换成字符串(文字)"的工具，把数字转成 str 后，就能和其他文字拼在一起打印啦。')
    #例子
    print('score = 100')
    print('print("得分：" + str(score))')
elif p == 'float':
    print('float',)
    print('是用来"转换成小数(浮点数)"的工具，比如带小数点的体重、身高或除法结果。')
    #例子
    print('h = float("1.52")')
    print('print(h + 0.05)  # 输出 1.57')
elif p == 'append':
    print('append',)
    print('是列表的"追加"方法，能在列表最后面塞进一个新元素，原列表会直接变长。')
    #例子
    print('bag = ["铅笔", "橡皮"]')
    print('bag.append("尺子")')
    print('print(bag)  # 输出 [\'铅笔\', \'橡皮\', \'尺子\']')
elif p == 'help' or p == '帮助':
    print('help',)
    print('小贴士：先输入英文关键字或符号（如 print、for、break、pass、==），再按回车就能看说明和例子啦！')
    #例子
    print('# 查关键字：print / input / for / while / def / return / break / continue / pass / exit / del')
    print('# 查符号：== / != / >= / <= / + - * / / [] / {} / () / : / #')
elif p == 'in':
    print('in',)
    print('是"在里面吗"的判断词，常用来看看某个元素是不是在列表里，或者某个字是不是在文字里。')
    #例子
    print('print("a" in "cat")  # 输出 True')
    print('print(2 in [1, 2, 3])  # 输出 True')
elif p == 'pop':
    print('pop',)
    print('是列表的"弹出/拿走"方法，默认把最后一个元素拿出来并返回，也能按位置编号拿走指定元素。')
    #例子
    print('nums = [10, 20, 30]')
    print('last = nums.pop()')
    print('print(last, nums)  # 输出 30 [10, 20]')
elif p == 'remove':
    print('remove',)
    print('是列表的"按值删除"方法，会删掉第一个匹配到的元素。')
    #例子
    print('items = ["书", "笔", "书"]')
    print('items.remove("书")')
    print('print(items)  # 输出 [\'笔\', \'书\']')
elif p == 'count':
    print('count',)
    print('是用来"数一数出现几次"的方法，能统计某个元素在列表里或某个字在字符串里出现了多少次。')
    #例子
    print('print("banana".count("a")  # 输出 3')
else:
    print('暂时没有收入这个代码喔')
#你看到了这里?
