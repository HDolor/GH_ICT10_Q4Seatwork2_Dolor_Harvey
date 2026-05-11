from pyscript import display, document
def cl(a):
    class cla:
        def __init__(self, nam, sec, sub):
            self.nam = nam
            self.sec=sec
            self.sub=sub
    ln=document.getElementById('nam').value
    ls=document.getElementById('sec').value
    lf=document.getElementById('sub').value
    cl3=cla({ln}, {ls}, {lf})
    display(f'Hi i\'m Aaron Dee from Sapphire, i like PE ', target="out")
    display(f'Hi i\'m Euan Martinez from Sapphire, i like Math ', target="out")
    display(f'Hi i\'m Alijah Lagman from Sapphire, i like English ', target="out")
    display(f'Hi i\'m Harvey Dolor, i like Science ', target="out")
    display(f'Hi i\'m Marcus Law from Sapphire, i like PE ', target="out")
    display(f'Hi i\'m {cl3.nam} from {cl3.sec} , i like {cl3.sub} ', target="out")