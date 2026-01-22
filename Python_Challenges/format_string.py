raw_username: str = " Py_Thon-ROCKS123!!! "
cleaned_username = raw_username.strip() \
                   .lower() \
                   .replace('-', '_') \
                   .replace('!','')

leading_eight_chars = cleaned_username[0:8]
has_python = "".join([c if c.isalpha() else "" for c in cleaned_username]).find("python")
has_digit = len(list(c if c.isdecimal() else "" for c in cleaned_username)) > 0

has_python_cond = "Has python" if has_python != -1 else "Doesn't have python"
has_digit_cond = "Has digit" if has_digit else "Doesn't have digit"

print(f"{cleaned_username}\n{leading_eight_chars}\n{has_python_cond}\n{has_digit_cond}")
