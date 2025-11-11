from PIL import Image
import math

image = Image.open("forest.jpg")
raster = image.load()

def lerp(a, b, p):
  #Define a linear interpolation function here
  pass

for y in range(image.height):
  for x in range(image.width):
    r, g, b, *_ = raster[x,y]

  #
    distance = math.sqrt((x-image.width//2)**2+(y-image.height//2)**2)

    if distance > 100:
      #Determine how far we are from the original radius 
      #and divide to keep it from getting too strong
      remaining_distance = (distance-100)/250

      #Force the values to be between 0 and 1 with a logistic sigmoid function
      black_strength = remaining_distance/(remaining_distance + 1)

      #Linearly interpolate between the current value and black (or any other value) 
      #based on the strength
      raster[x,y] = (lerp(r, 0, black_strength), lerp(g, 0, black_strength), lerp(b, 0, black_strength))

image.save("out.png")
