MAZE=[
       [1, 1, 0, 1, 1, 1, 0, 0, 1, 1],
       [1, 0, 0, 1, 1, 1, 0, 1, 1, 1],
       [0, 0, 1, 1, 1, 1, 0, 0, 0, 0],
       [0, 1, 1, 1, 1, 1, 1, 0, 1, 1],
       [0, 0, 0, 0, 0, 0, 0, 0, 1, 1],
       [1, 1, 1, 1, 0, 1, 1, 1, 1, 1],
       [1, 1, 1, 1, 0, 0, 0, 0, 0, 1],
       [1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
       ]


def printMAZE():
 for row in MAZE:
      rowASCII=''
      for col in row:
         if col==0:
            rowASCII+='□ '
         else: 
            rowASCII+='■ '
      print(rowASCII)

printMAZE()

def coridoare():
   for i in range(len(MAZE)):
    for j in range(len(MAZE[i])):
     if MAZE[i][j]==0:
         print(i,j)

coridoare()

def start():
   for i in range(len(MAZE)):
    for j in range (len(MAZE[i])):
       if i==0 and MAZE[i][j]==0:
             print('start:(',i,',',j,')')

def end():
   for i in range(len(MAZE)):
      for j in range (len(MAZE[i])):
       if i==len(MAZE)-1 and MAZE[i][j]==0:
             print('end:(',i,',',j,')')

start()
end()


def find_path():
   k=0
   for i in range(len(MAZE)):
      for j in range (len(MAZE[i])):
       while MAZE[i][j]!=MAZE[len(MAZE)-1][j]:
         while k<1:
          if MAZE[i][j]==0:
            k+=1
         print('path:(',i,',',j,')')
       if MAZE[i+1][j]==0:
         print('path:(',i+1,',',j,')')
        