import layout
import code

def begin():
    layout.password.delete(0, 'end')
    for i in range(5):
        lower = layout.lowercase.get()
        upper = layout.uppercase.get()
        number = layout.numerals.get()
        sign = layout.sign.get()
        abc = code.generate_password(lower, number, upper, sign)
        layout.password.insert("end", abc)
    

layout.action.config(command=begin)
