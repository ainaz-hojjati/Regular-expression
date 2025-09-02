import re

text = "This    is   a    sentence     with   extra   spaces."
cleaned_text = re.sub(r'\s+', ' ', text)
print(cleaned_text.strip())

#\s+ یعنی "یک یا چند فاصله" (می‌تونه فاصله، تب یا newline باشه).

#re.sub() این الگو رو با ' ' یعنی یک فاصله جایگزین می‌کنه.

#strip() برای حذف فاصله‌های اول یا آخر رشته است (اگه وجود داشته باشن).