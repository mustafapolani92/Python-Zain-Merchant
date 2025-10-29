class Character:
    # PRIVATE CharacterName : STRING
    # PRIVATE DateOfBirth : DATE
    # PRIVATE Intelligence : REAL
    # PRIVATE Speed : INTEGER
    def __init__(self,CharacterNameP,DateOfBirthP,IntelligenceP,SpeedP):
        self.__CharacterName = CharacterNameP
        self.__DateOfBirth = DateOfBirthP
        self.__Intelligence = IntelligenceP
        self.__Speed = SpeedP

    def GetIntelligence(self):
        return self.__Intelligence

    def GetName(self):
        return self.__CharacterName

    def SetIntelligence(self,IntelligenceS):
        self.__Intelligence = IntelligenceS

    def Learn(self):
        self.__Intelligence = self.__Intelligence + (self.__Intelligence * 0.1 )

    def ReturnAge(self):
        x = int(self.__DateOfBirth[-4:])
        Age = 2023 - x
        return Age

FirstCharacter = Character("Royal","1 January 2019",70,30)
FirstCharacter.Learn()
print("The Name of the Character is", FirstCharacter.GetName())
x = FirstCharacter.ReturnAge()
print("The Age of the Character is",x)
print("The intelligence of the character is ",FirstCharacter.GetIntelligence())


class MagicCharacter(Character):
    # PRIVATE Element : STRING
    def __init__(self,CharacterNameP,DateOfBirthP,IntelligenceP,SpeedP,ElementP):
        super().__init__(CharacterNameP,DateOfBirthP,IntelligenceP,SpeedP)
        self.__Element = ElementP
    def Learn(self):
        if self.__Element == "fire" or self.__Element == "water":
           super().SetIntelligence(super().GetIntelligence() + (super().GetIntelligence() * 0.2))
        elif self.__Element == "earth":
            super().SetIntelligence(super().GetIntelligence() + (super().GetIntelligence() * 0.3))
        else:
            super().Learn()
FirstMagic = MagicCharacter("Light","3 March 2018",75,22,"fire")
FirstMagic.Learn()
x = FirstMagic.ReturnAge()
print("The name of the character is",FirstMagic.GetName(),"and the age is",x,"and the intelligence is",FirstMagic.GetIntelligence())








