import cv2

from handtrackmodule import handDetector


class Button:
    def __init__(self,pos,width,height,value):
        self.pos = pos
        self.width = width
        self.height = height
        self.value = value

    def draw(self,img):
        cv2.rectangle(img,self.pos,(self.pos[0]+self.width,self.pos[1]+self.height),
                      (225,225,225),cv2.FILLED)
        cv2.rectangle(img,self.pos,(self.pos[0]+self.width,self.pos[1]+self.height),
                       (50,50,50),3)
        cv2.putText(img,self.value,(self.pos[0]+40,self.pos[1]+60),cv2.FONT_HERSHEY_PLAIN,
                      2,(50,50,50),2)

    def checkClick(self,x,y):
        if self.pos[0]<x<self.pos[0]+self.width and \
            self.pos[1]<y<self.pos[1]+self.height:
            cv2.rectangle(img,self.pos,(self.pos[0]+self.width,self.pos[1]+self.height),
                      (255,255,255),cv2.FILLED)
            cv2.rectangle(img,self.pos,(self.pos[0]+self.width,self.pos[1]+self.height),
                        (50,50,50),3)
            cv2.putText(img,self.value,(self.pos[0]+25,self.pos[1]+80),cv2.FONT_HERSHEY_PLAIN,
                      5,(0,0,0),5)
            return True
        else:
            return False  

cap = cv2.VideoCapture(0)
cap.set(3,1920)
cap.set(4,1080)

detector = handDetector(maxHand=1)

buttonListValues = [['7','8','9','*'],
                    ['4','5','6','-'],
                    ['1','2','3','+'],
                    ['0','/','.','=']]

buttonlist = []
for x in range(4):
    for y in range(4):
        xpos = x*100+800
        ypos = y*100+150
        buttonlist.append(Button((xpos,ypos),100,100,buttonListValues[y][x]))

myEquation =  ""
deleyCounter = 0


while True: 
    success,img = cap.read()
    img = cv2.flip(img,1)

    img = detector.findHands(img)
    lmlist,bbox = detector.findPosition(img)

    cv2.rectangle(img,(800,50),(800+400,70+100),
                      (225,225,225),cv2.FILLED)
    cv2.rectangle(img,(800,50),(800+400,70+100),
                       (50,50,50),3)

    for button in buttonlist:
        button.draw(img)

    if lmlist:
        length = detector.finddistance(8,12,img,lmlist)
        # print(length)
        x,y = lmlist[8][1:]
        if length<50:
            for i,button in enumerate(buttonlist):
                if button.checkClick(x,y) and deleyCounter==0:
                    myValue = buttonListValues[int(i%4)][int(i//4)]
                    if myValue == "=":
                        myEquation = str(eval(myEquation))
                    else:
                        myEquation += myValue
                    deleyCounter = 1
     
    if deleyCounter!=0:
        deleyCounter+=1
        if deleyCounter>10:
            deleyCounter = 0

    cv2.putText(img,myEquation,(810,115),cv2.FONT_HERSHEY_PLAIN,3,(50,50,50),3)

    cv2.imshow('Image',img)

    key = cv2.waitKey(1)
    if key == ord('c'):
        myEquation = ""
    elif key == ord('q'):
        break
    
    