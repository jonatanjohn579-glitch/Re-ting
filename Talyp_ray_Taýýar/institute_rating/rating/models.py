from django.db import models

class Faculty(models.Model):
    name = models.CharField("Fakultetiň ady", max_length=100)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Fakultet"
        verbose_name_plural = "Fakultetler"

class Student(models.Model):
    first_name = models.CharField("Ady", max_length=100)
    last_name = models.CharField("Familiýasy", max_length=100)
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE, verbose_name="Fakulteti")
    course = models.IntegerField("Kursy", choices=[(1, '1-nji kurs'), (2, '2-nji kurs'), (3, '3-nji kurs'), (4, '4-nji kurs'), (5, '5-nji kurs')])
    group = models.CharField("Topary", max_length=50)
    photo = models.ImageField("Suraty", upload_to='student_photos/', blank=True, null=True, help_text="Talybyň suraty")

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.faculty}, {self.course}-nji kurs)"

    class Meta:
        verbose_name = "Talyp"
        verbose_name_plural = "Talyplar"

class Performance(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, verbose_name="Talyp")

    crit1 = models.FloatField("1. Dersler boýunça ýetişik derejeleri (tapawutly bahalar bilen)", default=0, help_text="0-100 aralygynda")
    crit2 = models.FloatField("2. Dersler boýunça ýetişik derejeleri (hasap-synag tabşyryp bilmedikler)", default=0)
    crit3 = models.FloatField("3. Ylmy iş ýazmak boýunça", default=0)
    crit4 = models.FloatField("4. Ylmy makala ýazmak boýunça", default=0)
    crit5 = models.FloatField("5. Makala ýazmak boýunça", default=0)
    crit6 = models.FloatField("6. Ýurdumyzyň ýokary okuw mekdepleriniň arasynda bäsleşiklere gatnaşyk", default=0)
    crit7 = models.FloatField("7. Döwlet derejesindäki bäsleşiklere gatnaşyk", default=0)
    crit8 = models.FloatField("8. Halkara derejesindäki bäsleşiklere gatnaşyk", default=0)
    crit9 = models.FloatField("9. Ylmy amaly maslahatlara gatnaşyk", default=0)
    crit10 = models.FloatField("10. Sport we medeni çärelere gatnaşyk", default=0)
    crit11 = models.FloatField("11. Dabaraly çärelere gatnaşyk", default=0)
    crit12 = models.FloatField("12. Syýasy jemgyýetçilik çärelere gatnaşyk", default=0)
    crit13 = models.FloatField("13. Meýletinçiler toparyndaky işjeňlik", default=0)
    crit14 = models.FloatField("14. Tertip-düzgün boýunça özüni alyp baryş", default=0)
    crit15 = models.FloatField("15. Park-hojalyk işlerine gatnaşyk (16 hepdäniň ortaçasy)", default=0)
    crit16 = models.FloatField("16. Mugallymlaryň beren bahalary", default=0)
    crit17 = models.FloatField("17. Ýolbaşçynyň beren bahasy", default=0)

    def total_score(self):
        """Jemi baly hasaplaýar (prosentsiz, diňe goşmaça)"""
        values = [
            self.crit1, self.crit2, self.crit3, self.crit4, self.crit5,
            self.crit6, self.crit7, self.crit8, self.crit9, self.crit10,
            self.crit11, self.crit12, self.crit13, self.crit14, self.crit15,
            self.crit16, self.crit17
        ]
        return sum(values)  # Diňe jemi, prosente öwürilmez

    def __str__(self):
        return f"{self.student} - Jemi Bal: {self.total_score()}"

    class Meta:
        verbose_name = "Ýetişik netijesi"
        verbose_name_plural = "Ýetişik netijeleri"