values = '3x - yx + 3x - x' # [3x , yx, 3x, x]





val = ''

for index, value in enumerate(values):
    res = ''
    
    if value.isalnum():
        res += value
    else:
        res = ''
        val = ''
        
    val = res
    
    print('value ;', val)