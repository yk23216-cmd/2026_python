# import pandas as pd
# # Pandas 提供自訂的索引(index)
# # 列表(list)的索引固定是數字，所以只能用數字來存取資料
# # 字典(dict)雖然有 key 可以自訂，但無法像 Pandas 一樣快速進行切片、篩選或運算，查詢方式較死板，缺乏資料表格的結構感
# s1=pd.Series([90,80],index=["數學","英文"])
# # Pandas 可以自動對齊不同來源的數據
# # 當兩個 Series 或 DataFrame 相加時，Pandas 會根據 index 對齊資料
# # 即使兩份資料來源的順序或欄位不一樣，也能正確配對相同的 index
# s2=pd.Series([85,70],index=["英文","數學"])
# print(s1+s2)
# # 數學    160
# # 英文    165
# # dtype: int64

# import pandas as pd
# import numpy as np
# # 方法1 : 使用列表建立Series物件(自動給 0,1,2...索引)
# s1=pd.Series([90,85,78])
# print(s1)
# # 0    90
# # 1    85
# # 2    78
# # dtype: int64
# #
# # 方法2 : 使用列表建立Series物件並自訂索引
# s2=pd.Series([90,85,78],index=["小明","小華","小蘭"])
# print(s2)
# # 小明    90
# # 小華    85
# # 小蘭    78
# # dtype: int64
# #
# # 方法3 : 使用字典建立Series物件(key 自動變成 index)
# s3=pd.Series({"小明": 90,"小華": 85,"小蘭": 78})
# print(s3)
# # 小明    90
# # 小華    85
# # 小蘭    78
# # dtype: int64
# #
# # 方法4 ：從 NumPy 陣列建立
# s4 = pd.Series(np.array([1, 2, 3]), dtype="float64")
# print(s4.dtype)  # float64
# # 小明    90
# # 小華    85
# # 小蘭    78
# # dtype: int64

# import pandas as pd
# # 指定資料型態
# # 32 表示佔用 32 個 bit (= 4 bytes)
# # 64 表示佔用 64 個 bit (= 8 bytes)
# # bit 越多，能表示的數字範圍就越大
# score = pd.Series([90, 85, 78], dtype="float64")
# print(score.dtype)
# print(score)

# import pandas as pd
# s=pd.Series([10,20,30,40],index=["a","b","c","d"])
# print(s.index)

# import pandas as pd
# s=pd.Series([100,200,300],index=["Apple","Banana","Cherry"])
# print(s)

# import pandas as pd
# s1=pd.Series([10,20],index=["X","Y"])
# s2=pd.Series([5,15],index=["Y","X"])
# print(s1-s2)

# import pandas as pd
# s = pd.Series([90, 85, 78, 92], index=["小明", "小華", "小蘭", "小美"])
# print("數值陣列:", s.values)  # [90 85 78 92] -> 回傳 NumPy 陣列
# print("索引標籤:", s.index)   # Index(['小明', '小華', '小蘭', '小美'], dtype='str')
# print("Series物件儲存的資料型態", s.dtype)   # int64
# print("形狀(列數，欄數)", s.shape)    # (4,)
# print("元素總數", s.size)     # 4

# import pandas as pd
# s = pd.Series(list(map(int,input().strip().split(" "))))
# print(s.size)
# print(s.max())

# import pandas as pd
# import numpy as np
# # 方法1：從 dict 建立(最常用)
# # (key 為欄位名稱，Value 為 List)
# df = pd.DataFrame({"姓名":["小明","小華","小蘭"],"數學":[90, 78, 85],"英文":[85, 92, 88]})
# print(df)
# #    姓名  數學  英文
# # 0  小明  90  85
# # 1  小華  78  92
# # 2  小蘭  85  88
# #
# # 方法2：從 list of dict 建立（每列一筆資料）
# data = [{"姓名": "小明", "數學": 90},{"姓名": "小華", "數學": 78}]
# df2 = pd.DataFrame(data)
# #
# # 方法3：從 NumPy 二維陣列建立，並指定欄位
# arr = np.array([[90, 85], [78, 92]])
# df3 = pd.DataFrame(arr, columns=["數學", "英文"], index=["小明", "小華"])
# #
# # 方法4：從 list of list 建立
# df4 = pd.DataFrame([["小明", 90], ["小華", 78]],columns=["姓名", "數學"])
# #
# # 方法5：把 Series 組成 DataFrame
# s1 = pd.Series([90, 78], index=["小明", "小華"])
# s2 = pd.Series([85, 92], index=["小明", "小華"])
# # 透過字典將 Series 組合為 DataFrame
# df = pd.DataFrame({"數學": s1, "英文": s2})
# print(df)
# #     數學  英文
# # 小明  90   85
# # 小華  78   92
# #
# # 若兩個 Series 索引不同，Pandas 會聯集並補 NaN
# s3 = pd.Series([100, 95], index=["小華", "小蘭"])
# df2 = pd.DataFrame({"數學": s1, "英文": s3})
# print(df2)
# #       數學     英文
# # 小明  90.0    NaN
# # 小華  78.0  100.0
# # 小蘭   NaN   95.0

# import pandas as pd
# import numpy as np
# # 常見建立函式
# # 空 DataFrame
# df = pd.DataFrame()
# #
# # 用全 0 建立
# df = pd.DataFrame(0,index=[1,2,3],columns=["A","B"])
# #
# # 用 np.nan 建立
# df = pd.DataFrame(np.nan,index=[1,2],columns=["A","B"])

# import pandas as pd
# import numpy as np
# a=int(input())
# b=int(input())
# df=pd.DataFrame([[a,b]],columns=["A","B"])
# print(df)

# import pandas as pd
# import numpy as np
# n=int(input())
# L=[]
# for i in range(n):
#     a=input().strip().split(" ")
#     L.append(a)
# df=pd.DataFrame(L,columns=["姓名","分數"])
# print(df)

# import pandas as pd
# data = {"City": ["Taipei", "Taichung"],"Population": [2500000, 2800000]}
# df = pd.DataFrame(data)
# print(df)

# import pandas as pd
# s1 = pd.Series([170, 165], index=["A","B"])
# s2 = pd.Series([65, 55], index=["A","B"])
# df = pd.DataFrame({"身高": s1, "體重": s2})
# print(df)

# import pandas as pd
# df=pd.DataFrame({"姓名":["小明","小華","小蘭"],"數學":[90,78,85],"英文":[85,92,88]},index=["A","B","C"])
# print(df.shape)# (3, 3) 三列三欄
# print(df.columns)# Index(['姓名', '數學', '英文'], dtype='object')
# print(df.index)# Index(['A', 'B', 'C'], dtype='object')
# print(df.dtypes)# 每一欄的資料型態
# print(df.values)# 回傳 NumPy 二維陣列

# import pandas as pd
# s = pd.Series([1, 2, 3], index=["a", "b", "c"])
# s2 = pd.Series([4, 5], index=["b", "d"])
# df = pd.DataFrame({"X": s, "Y": s2})
# print(df.shape)  

# import pandas as pd
# n,m=map(int,input().split(" "))
# data=[]
# for _ in range(n):
#     data.append(list(map(int,input().strip().split(" "))))
# cols=["C"+str(i+1) for i in range(m)]
# df=pd.DataFrame(data,columns=cols)
# print(df.shape)
# print(df.columns)

# import pandas as pd
# nums = [1, 2, 3]
# data=[]
# for i in nums:
#     row = [] 
#     for j in nums:
#         row.append(i * j)  
#     data.append(row)   
# df = pd.DataFrame(data, index=nums, columns=nums)
# print(df)

# import pandas as pd
# # 1. 建立範例 DataFrame 並寫入 CSV 檔案
# sales_df = pd.DataFrame({"商品名稱": ["拿鐵", "美式咖啡", "抹茶歐蕾"],"單價": [120, 90, 130],"銷量": [35, 50, 22]})
# # index=False 表示不把預設的 0,1,2 索引寫成獨立一欄
# # encoding="utf-8-sig" 可以避免中文亂碼
# sales_df.to_csv("coffee_sales.csv", index=False, encoding="utf-8-sig")
# print("已成功寫出 coffee_sales.csv ")
# #
# # 2. 讀取剛剛建立的 CSV 檔案
# # (1) 基本讀取
# loaded_csv = pd.read_csv("coffee_sales.csv", encoding="utf-8-sig")
# print("--- 讀取 CSV 結果 ---")
# print(loaded_csv)
# #
# # (2) 指定分隔符（不一定是逗號）
# # df = pd.read_csv("coffee_sales.csv", sep="\t")  # 用 tab 分隔
# #
# # (3) 沒有標題列時，自動產生欄位名
# # header = 數字，設定該欄為標題列
# df = pd.read_csv("coffee_sales.csv", header=None)
# print("\n--- 自動產生欄位名 --- ")
# print(df)
# #
# # (4) 指定欄位名稱
# df = pd.read_csv("coffee_sales.csv", names=["飲料1", "飲料2", "飲料3"])
# print("\n--- 指定欄位名稱 --- ")
# print(df)
# #
# # (5) 指定第一欄作為索引
# df = pd.read_csv("coffee_sales.csv", index_col=0)
# print("\n--- 指定第一欄作為索引 --- ")
# print(df)
# #
# # (6) 只讀取前 n 列
# # nrows=2 會讀取第 1 列欄位名稱加上前 2 筆資料列
# df = pd.read_csv("coffee_sales.csv", nrows=2)
# print("\n--- 只讀取前 2 列 --- ")
# print(df)
# #
# # (7) 跳過前 n 列
# # skiprows=2 會先跳過檔案最前面的 2 行
# # 然後把剩下的第 3 行當作欄位標題列（Header）
# df = pd.read_csv("coffee_sales.csv", skiprows=2)
# print("\n--- 跳過前 2 列 --- ")
# print(df)

# # 3. 讀取後做簡單計算，再另存新檔
# loaded_csv["營業額"] = loaded_csv["單價"] * loaded_csv["銷量"]
# loaded_csv.to_csv("coffee_sales_revenue.csv", index=False, encoding="utf-8-sig")
# print("\n--- 新增營業額後另存新檔 ---")
# print(loaded_csv)

# import pandas as pd
# df = pd.DataFrame({'Col1': [1, 2], 'Col2': ['A', 'B']})
# df.to_csv("test.csv", index=False, encoding="utf-8-sig")
# n_df = pd.read_csv("test.csv", encoding="utf-8-sig")
# print(n_df)

