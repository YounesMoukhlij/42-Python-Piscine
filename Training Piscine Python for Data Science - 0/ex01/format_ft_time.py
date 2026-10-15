import time
import datetime

text_1 = "Seconds since January 1, 1970: "
text_2 = " in scientific notation"
currenttime = time.time()
formatedtime = f"{currenttime:,.4f}"
scientific = f"{currenttime:.2e}"
print(f'{text_1 + formatedtime + " or " + scientific  + text_2}')
print(f'{datetime.date.today().strftime("%b %d %Y")}')
