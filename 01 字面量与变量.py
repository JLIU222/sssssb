# #字面量指程序中，直接书写的
# # 布尔类型（bool）  True (1) False (0)
# # 字面量的写法
# from enum import nonmember
# print(100)#整数（int）
# print(3.14)#浮点数、小数
# print(True)#布尔（bool）首字母需要大写
# print(False)#布尔（bool）首字母需要大写
# print(None)#空值（NoneType）
#
#
# # 布尔类型本质也是整数类型True (1) False (0)
# print(True + 1)
# print(False - 1)#注意大写

# 变量---->Python是动态类型语言  一个变量可以存储不同类型的数据的。但是在项目开发中，推荐变量只存储一种类型的数据）
# num = 1114.1
# print(num)
# num = num+1
# print(num)
# num = "OK"
# print(num)
# niu = 1112

#
# # 案例
# base = 20.7 # 基础播放量
# incr = 50  #每个月新增播放量
# print("未来一个月的播放总量：",base + incr )
# print("未来两个月的播放总量：",base + incr +incr)
# # 案例-升级 一次定义多个变量
# base,incr =20.7,50
# print("未来一个月的播放总量" , base + incr)
# jin,liu="loveLY",66
# print(jin)
# print(liu)
# name="liuYang"
# age=18
# color=" pink"
# print(name + color)
# print
drink1="Spirit"
ice_cream1="Qiaolezi"
print(drink1)
print(ice_cream1)
zhang=drink1
