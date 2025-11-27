square_area=lambda side:side*side
rectangle_area=lambda length,width:length*width
triangle_area=lambda base,height:0.5*base*height
print("area of square(side=5):",square_area(5))
print("area of rectangle(length=10,width=4):",rectangle_area(10,4))
print("area of triangle(base=6,height=8):",triangle_area(6,8))