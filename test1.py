#import requests
import xToolkit

all_tests = xToolkit.xfile.read("随访病例.xls").excel_to_dict(sheet=0)
print("所有：" , all_tests)

#for test in all_tests: H

#requests.request（）