from django.db import models

# Create your models here.
from django.db import models



class Addmission(models.Model):
    CLASS_CHOICES = [
        (1, "1ನೇ ತರಗತಿ"),
        (2, "2ನೇ ತರಗತಿ"),
        (3, "3ನೇ ತರಗತಿ"),
        (4, "4ನೇ ತರಗತಿ"),
        (5, "5ನೇ ತರಗತಿ"),
        (6, "1ರಿಂದ 5ನೇ ತರಗತಿ"),  
        (7, "6ನೇ ತರಗತಿ"),
        (8, "7ನೇ ತರಗತಿ"),
        (9, "6ರಿಂದ 7ನೇ ತರಗತಿ"),
        (10, "1ರಿಂದ 7ನೇ ತರಗತಿ"),
    ]

    std = models.IntegerField(choices=CLASS_CHOICES, verbose_name="ತರಗತಿ")
    boys = models.IntegerField(verbose_name="ಗಂಡು")
    girls = models.IntegerField(verbose_name="ಹೆಣ್ಣು")
    total = models.IntegerField(verbose_name="ಒಟ್ಟು")
    month = models.DateField(verbose_name="ತಿಂಗಳು")

class TableData(models.Model):
    date = models.DateField(unique=True)
    # first row for ಗಂಡು 
    gg1 = models.IntegerField(default=0)
    gh1 = models.IntegerField(default=0)
    go1 = models.IntegerField(default=0)

    gg2 = models.IntegerField(default=0)
    gh2 = models.IntegerField(default=0)
    go2 = models.IntegerField(default=0)

    gg3 = models.IntegerField(default=0)
    gh3 = models.IntegerField(default=0)
    go3 = models.IntegerField(default=0)

    gg4 = models.IntegerField(default=0)
    gh4 = models.IntegerField(default=0)
    go4 = models.IntegerField(default=0)

    gg5 = models.IntegerField(default=0)
    gh5 = models.IntegerField(default=0)
    go5 = models.IntegerField(default=0)

    gg1_5 = models.IntegerField(default=0)
    gh1_5 = models.IntegerField(default=0)
    gt1_5 = models.IntegerField(default=0)

    gg6 = models.IntegerField(default=0)
    gh6 = models.IntegerField(default=0)
    go6 = models.IntegerField(default=0)

    gg7 = models.IntegerField(default=0)
    gh7 = models.IntegerField(default=0)
    go7 = models.IntegerField(default=0)

    gg6_7 = models.IntegerField(default=0)
    gh6_7 = models.IntegerField(default=0)
    go6_7 = models.IntegerField(default=0)

    gg1_7 = models.IntegerField(default=0)
    gh1_7 = models.IntegerField(default=0)
    go1_7 = models.IntegerField(default=0)

    #second row ಹೆಣ್ಣು
    hg1 = models.IntegerField(default=0)
    hh1 = models.IntegerField(default=0)
    ho1 = models.IntegerField(default=0)

    hg2 = models.IntegerField(default=0)
    hh2 = models.IntegerField(default=0)
    ho2 = models.IntegerField(default=0)

    hg3 = models.IntegerField(default=0)
    hh3 = models.IntegerField(default=0)
    ho3 = models.IntegerField(default=0)

    hg4 = models.IntegerField(default=0)
    hh4 = models.IntegerField(default=0)
    ho4 = models.IntegerField(default=0)

    hg5 = models.IntegerField(default=0)
    hh5 = models.IntegerField(default=0)
    ho5 = models.IntegerField(default=0)

    hg1_5 = models.IntegerField(default=0)
    hh1_5 = models.IntegerField(default=0)
    ht1_5 = models.IntegerField(default=0)

    hg6 = models.IntegerField(default=0)
    hh6 = models.IntegerField(default=0)
    ho6 = models.IntegerField(default=0)

    hg7 = models.IntegerField(default=0)
    hh7 = models.IntegerField(default=0)
    ho7 = models.IntegerField(default=0)

    hg6_7 = models.IntegerField(default=0)
    hh6_7 = models.IntegerField(default=0)
    ho6_7 = models.IntegerField(default=0)

    hg1_7 = models.IntegerField(default=0)
    hh1_7 = models.IntegerField(default=0)
    ho1_7 = models.IntegerField(default=0)


    #Third row ಒಟ್ಟು
    tg1 = models.IntegerField(default=0)
    th1 = models.IntegerField(default=0)
    to1 = models.IntegerField(default=0)

    tg2 = models.IntegerField(default=0)
    th2 = models.IntegerField(default=0)
    to2 = models.IntegerField(default=0)

    tg3 = models.IntegerField(default=0)
    th3 = models.IntegerField(default=0)
    to3 = models.IntegerField(default=0)

    tg4 = models.IntegerField(default=0)
    th4 = models.IntegerField(default=0)
    to4 = models.IntegerField(default=0)

    tg5 = models.IntegerField(default=0)
    th5 = models.IntegerField(default=0)
    to5 = models.IntegerField(default=0)

    tg1_5 = models.IntegerField(default=0)
    th1_5 = models.IntegerField(default=0)
    tt1_5 = models.IntegerField(default=0)

    tg6 = models.IntegerField(default=0)
    th6 = models.IntegerField(default=0)
    to6 = models.IntegerField(default=0)

    tg7 = models.IntegerField(default=0)
    th7 = models.IntegerField(default=0)
    to7 = models.IntegerField(default=0)

    tg6_7 = models.IntegerField(default=0)
    th6_7 = models.IntegerField(default=0)
    to6_7 = models.IntegerField(default=0)

    tg1_7 = models.IntegerField(default=0)
    th1_7 = models.IntegerField(default=0)
    to1_7 = models.IntegerField(default=0)


    # def __str__(self):
    #     return f"{self.date} - {self.category}"
    def save(self, *args, **kwargs):
        def to_int(value):
            try:
                return int(value)
            except (TypeError, ValueError):
                return 0

        print("hhhhhhhhhhhhhhhhh",self.gg1)
        """ Auto-calculates total columns before saving the instance. """
        # gandu row 
        self.go1 = to_int(self.gg1) + to_int(self.gh1)
        print("go1",self.go1)
       
        self.go2 = to_int(self.gg2) + to_int(self.gh2)
        self.go3 = to_int(self.gg3) + to_int(self.gh3)
        self.go4 = to_int(self.gg4) + to_int(self.gh4)
        self.go5 = to_int(self.gg5) + to_int(self.gh5)
        self.gg1_5 = to_int(self.gg1) + to_int(self.gg2) + to_int(self.gg3) + to_int(self.gg4) + to_int(self.gg5)
        self.gh1_5 = to_int(self.gh1) + to_int(self.gh2) + to_int(self.gh3) + to_int(self.gh4) + to_int(self.gh5)
        print(self.gg1_5,"--------")
        self.gt1_5 = self.gg1_5 + self.gh1_5
        self.go6 = to_int(self.gg6) + to_int(self.gh6)
        self.go7 = to_int(self.gg7) + to_int(self.gh7)
        self.gg6_7 = to_int(self.gg6) + to_int(self.gg7)
        self.gh6_7 = to_int(self.gh6) + to_int(self.gh7)
        self.go6_7 = self.gg6_7 + self.gh6_7
        self.gg1_7 = self.gg1_5 + self.gg6_7
        self.gh1_7 = self.gh1_5 + self.gh6_7
        self.go1_7 = self.gg1_7 + self.gh1_7

        # hennu row
        self.ho1 = to_int(self.hg1) + to_int(self.hh1)
        self.ho2 = to_int(self.hg2) + to_int(self.hh2)
        self.ho3 = to_int(self.hg3) + to_int(self.hh3)
        self.ho4 = to_int(self.hg4) + to_int(self.hh4)
        self.ho5 = to_int(self.hg5) + to_int(self.hh5)
        self.hg1_5 = to_int(self.hg1) + to_int(self.hg2) + to_int(self.hg3) + to_int(self.hg4) + to_int(self.hg5)
        self.hh1_5 = to_int(self.hh1) + to_int(self.hh2) + to_int(self.hh3) + to_int(self.hh4) + to_int(self.hh5)
        self.ht1_5 = self.hg1_5 + self.hh1_5
        self.ho6 = to_int(self.hg6) + to_int(self.hh6)
        self.ho7 = to_int(self.hg7) + to_int(self.hh7)
        self.hg6_7 = to_int(self.hg6) + to_int(self.hg7)
        self.hh6_7 = to_int(self.hh6) + to_int(self.hh7)
        self.ho6_7 = self.hg6_7 + self.hh6_7
        self.hg1_7 = self.hg1_5 + self.hg6_7
        self.hh1_7 = self.hh1_5 + self.hh6_7
        self.ho1_7 = self.hg1_7 + self.hh1_7


        # total row
        self.tg1 = to_int(self.gg1) + to_int(self.hg1)
        self.th1= to_int(self.gh1) + to_int(self.hh1)
        self.to1= self.tg1 + self.th1

        self.tg2 = to_int(self.gg2) + to_int(self.hg2)
        self.th2= to_int(self.gh2) + to_int(self.hh2)
        self.to2= self.tg2 + self.th2

        
        self.tg3 = to_int(self.gg3) + to_int(self.hg3)
        self.th3= to_int(self.gh3) + to_int(self.hh3)
        self.to3= self.tg3 + self.th3

        self.tg4 = to_int(self.gg4) + to_int(self.hg4)
        self.th4= to_int(self.gh4) + to_int(self.hh4)
        self.to4= self.tg4 + self.th4

        self.tg5 = to_int(self.gg5) + to_int(self.hg5)
        self.th5= to_int(self.gh5) + to_int(self.hh5)
        self.to5= self.tg5 + self.th5

        self.tg1_5 = to_int(self.gg1_5) + to_int(self.hg1_5)
        self.th1_5= to_int(self.gh1_5) + to_int(self.hh1_5)
        self.tt1_5= self.tg1_5 + self.th1_5

        self.tg6 = to_int(self.gg6) + to_int(self.hg6)
        self.th6= to_int(self.gh6) + to_int(self.hh6)
        self.to6= self.tg6 + self.th6

        self.tg7 = to_int(self.gg7) + to_int(self.hg7)
        self.th7= to_int(self.gh7) + to_int(self.hh7)
        self.to7= self.tg7 + self.th7

        self.tg6_7 = to_int(self.gg6_7) + to_int(self.hg6_7)
        self.th6_7= to_int(self.gh6_7) + to_int(self.hh6_7)
        self.to6_7= self.tg6_7 + self.th6_7

        self.tg1_7 = to_int(self.gg1_7) + to_int(self.hg1_7)
        self.th1_7= to_int(self.gh1_7) + to_int(self.hh1_7)
        self.to1_7= self.tg1_7 + self.th1_7
        
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.date}"
    



class GovtTableData(models.Model):
    date = models.DateField(unique=True)
    # first row for ಗಂಡು 
    gg1 = models.IntegerField(default=0)
    gh1 = models.IntegerField(default=0)
    go1 = models.IntegerField(default=0)

    gg2 = models.IntegerField(default=0)
    gh2 = models.IntegerField(default=0)
    go2 = models.IntegerField(default=0)

    gg3 = models.IntegerField(default=0)
    gh3 = models.IntegerField(default=0)
    go3 = models.IntegerField(default=0)

    gg4 = models.IntegerField(default=0)
    gh4 = models.IntegerField(default=0)
    go4 = models.IntegerField(default=0)

    gg5 = models.IntegerField(default=0)
    gh5 = models.IntegerField(default=0)
    go5 = models.IntegerField(default=0)

    gg1_5 = models.IntegerField(default=0)
    gh1_5 = models.IntegerField(default=0)
    gt1_5 = models.IntegerField(default=0)

    gg6 = models.IntegerField(default=0)
    gh6 = models.IntegerField(default=0)
    go6 = models.IntegerField(default=0)

    gg7 = models.IntegerField(default=0)
    gh7 = models.IntegerField(default=0)
    go7 = models.IntegerField(default=0)

    gg6_7 = models.IntegerField(default=0)
    gh6_7 = models.IntegerField(default=0)
    go6_7 = models.IntegerField(default=0)

    gg1_7 = models.IntegerField(default=0)
    gh1_7 = models.IntegerField(default=0)
    go1_7 = models.IntegerField(default=0)

    #second row ಹೆಣ್ಣು
    hg1 = models.IntegerField(default=0)
    hh1 = models.IntegerField(default=0)
    ho1 = models.IntegerField(default=0)

    hg2 = models.IntegerField(default=0)
    hh2 = models.IntegerField(default=0)
    ho2 = models.IntegerField(default=0)

    hg3 = models.IntegerField(default=0)
    hh3 = models.IntegerField(default=0)
    ho3 = models.IntegerField(default=0)

    hg4 = models.IntegerField(default=0)
    hh4 = models.IntegerField(default=0)
    ho4 = models.IntegerField(default=0)

    hg5 = models.IntegerField(default=0)
    hh5 = models.IntegerField(default=0)
    ho5 = models.IntegerField(default=0)

    hg1_5 = models.IntegerField(default=0)
    hh1_5 = models.IntegerField(default=0)
    ht1_5 = models.IntegerField(default=0)

    hg6 = models.IntegerField(default=0)
    hh6 = models.IntegerField(default=0)
    ho6 = models.IntegerField(default=0)

    hg7 = models.IntegerField(default=0)
    hh7 = models.IntegerField(default=0)
    ho7 = models.IntegerField(default=0)

    hg6_7 = models.IntegerField(default=0)
    hh6_7 = models.IntegerField(default=0)
    ho6_7 = models.IntegerField(default=0)

    hg1_7 = models.IntegerField(default=0)
    hh1_7 = models.IntegerField(default=0)
    ho1_7 = models.IntegerField(default=0)


    #Third row ಒಟ್ಟು
    tg1 = models.IntegerField(default=0)
    th1 = models.IntegerField(default=0)
    to1 = models.IntegerField(default=0)

    tg2 = models.IntegerField(default=0)
    th2 = models.IntegerField(default=0)
    to2 = models.IntegerField(default=0)

    tg3 = models.IntegerField(default=0)
    th3 = models.IntegerField(default=0)
    to3 = models.IntegerField(default=0)

    tg4 = models.IntegerField(default=0)
    th4 = models.IntegerField(default=0)
    to4 = models.IntegerField(default=0)

    tg5 = models.IntegerField(default=0)
    th5 = models.IntegerField(default=0)
    to5 = models.IntegerField(default=0)

    tg1_5 = models.IntegerField(default=0)
    th1_5 = models.IntegerField(default=0)
    tt1_5 = models.IntegerField(default=0)

    tg6 = models.IntegerField(default=0)
    th6 = models.IntegerField(default=0)
    to6 = models.IntegerField(default=0)

    tg7 = models.IntegerField(default=0)
    th7 = models.IntegerField(default=0)
    to7 = models.IntegerField(default=0)

    tg6_7 = models.IntegerField(default=0)
    th6_7 = models.IntegerField(default=0)
    to6_7 = models.IntegerField(default=0)

    tg1_7 = models.IntegerField(default=0)
    th1_7 = models.IntegerField(default=0)
    to1_7 = models.IntegerField(default=0)


    # def __str__(self):
    #     return f"{self.date} - {self.category}"
    def save(self, *args, **kwargs):
        def to_int(value):
            try:
                return int(value)
            except (TypeError, ValueError):
                return 0

        print("hhhhhhhhhhhhhhhhh",self.gg1)
        """ Auto-calculates total columns before saving the instance. """
        # gandu row 
        self.go1 = to_int(self.gg1) + to_int(self.gh1)
        print("go1",self.go1)
       
        self.go2 = to_int(self.gg2) + to_int(self.gh2)
        self.go3 = to_int(self.gg3) + to_int(self.gh3)
        self.go4 = to_int(self.gg4) + to_int(self.gh4)
        self.go5 = to_int(self.gg5) + to_int(self.gh5)
        self.gg1_5 = to_int(self.gg1) + to_int(self.gg2) + to_int(self.gg3) + to_int(self.gg4) + to_int(self.gg5)
        self.gh1_5 = to_int(self.gh1) + to_int(self.gh2) + to_int(self.gh3) + to_int(self.gh4) + to_int(self.gh5)
        print(self.gg1_5,"--------")
        self.gt1_5 = self.gg1_5 + self.gh1_5
        self.go6 = to_int(self.gg6) + to_int(self.gh6)
        self.go7 = to_int(self.gg7) + to_int(self.gh7)
        self.gg6_7 = to_int(self.gg6) + to_int(self.gg7)
        self.gh6_7 = to_int(self.gh6) + to_int(self.gh7)
        self.go6_7 = self.gg6_7 + self.gh6_7
        self.gg1_7 = self.gg1_5 + self.gg6_7
        self.gh1_7 = self.gh1_5 + self.gh6_7
        self.go1_7 = self.gg1_7 + self.gh1_7

        # hennu row
        self.ho1 = to_int(self.hg1) + to_int(self.hh1)
        self.ho2 = to_int(self.hg2) + to_int(self.hh2)
        self.ho3 = to_int(self.hg3) + to_int(self.hh3)
        self.ho4 = to_int(self.hg4) + to_int(self.hh4)
        self.ho5 = to_int(self.hg5) + to_int(self.hh5)
        self.hg1_5 = to_int(self.hg1) + to_int(self.hg2) + to_int(self.hg3) + to_int(self.hg4) + to_int(self.hg5)
        self.hh1_5 = to_int(self.hh1) + to_int(self.hh2) + to_int(self.hh3) + to_int(self.hh4) + to_int(self.hh5)
        self.ht1_5 = self.hg1_5 + self.hh1_5
        self.ho6 = to_int(self.hg6) + to_int(self.hh6)
        self.ho7 = to_int(self.hg7) + to_int(self.hh7)
        self.hg6_7 = to_int(self.hg6) + to_int(self.hg7)
        self.hh6_7 = to_int(self.hh6) + to_int(self.hh7)
        self.ho6_7 = self.hg6_7 + self.hh6_7
        self.hg1_7 = self.hg1_5 + self.hg6_7
        self.hh1_7 = self.hh1_5 + self.hh6_7
        self.ho1_7 = self.hg1_7 + self.hh1_7


        # total row
        self.tg1 = to_int(self.gg1) + to_int(self.hg1)
        self.th1= to_int(self.gh1) + to_int(self.hh1)
        self.to1= self.tg1 + self.th1

        self.tg2 = to_int(self.gg2) + to_int(self.hg2)
        self.th2= to_int(self.gh2) + to_int(self.hh2)
        self.to2= self.tg2 + self.th2

        
        self.tg3 = to_int(self.gg3) + to_int(self.hg3)
        self.th3= to_int(self.gh3) + to_int(self.hh3)
        self.to3= self.tg3 + self.th3

        self.tg4 = to_int(self.gg4) + to_int(self.hg4)
        self.th4= to_int(self.gh4) + to_int(self.hh4)
        self.to4= self.tg4 + self.th4

        self.tg5 = to_int(self.gg5) + to_int(self.hg5)
        self.th5= to_int(self.gh5) + to_int(self.hh5)
        self.to5= self.tg5 + self.th5

        self.tg1_5 = to_int(self.gg1_5) + to_int(self.hg1_5)
        self.th1_5= to_int(self.gh1_5) + to_int(self.hh1_5)
        self.tt1_5= self.tg1_5 + self.th1_5

        self.tg6 = to_int(self.gg6) + to_int(self.hg6)
        self.th6= to_int(self.gh6) + to_int(self.hh6)
        self.to6= self.tg6 + self.th6

        self.tg7 = to_int(self.gg7) + to_int(self.hg7)
        self.th7= to_int(self.gh7) + to_int(self.hh7)
        self.to7= self.tg7 + self.th7

        self.tg6_7 = to_int(self.gg6_7) + to_int(self.hg6_7)
        self.th6_7= to_int(self.gh6_7) + to_int(self.hh6_7)
        self.to6_7= self.tg6_7 + self.th6_7

        self.tg1_7 = to_int(self.gg1_7) + to_int(self.hg1_7)
        self.th1_7= to_int(self.gh1_7) + to_int(self.hh1_7)
        self.to1_7= self.tg1_7 + self.th1_7
        
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.date}"
    
