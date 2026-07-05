import openpyxl as oxl

wb = oxl.load_workbook('excel_input.xlsx')
sh = wb["Sheet1"]
v = sh.cell(5,3).value
print(v)

rc = sh.max_row
print("row count: ", rc)
cc = sh.max_column
print("column count: ", cc)

for r in range(rc):
    for c in range(cc):
        print(sh.cell(r+1,c+1).value, end=" ")
    print()
