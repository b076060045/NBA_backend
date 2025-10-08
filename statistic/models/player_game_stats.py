from django.db import models

class PlayerGameStats(models.Model):
    """
    Model to store player statistics for each game.
    """
    id = models.AutoField(primary_key=True)
    gameId = models.CharField(max_length=20, db_column='gameId', db_index=True, help_text="Unique identifier for the game")
    teamId = models.CharField(max_length=20, db_column='teamId', db_index=True, help_text="Team identifier")
    teamCity = models.CharField(max_length=50, db_column='teamCity', help_text="City of the team")
    teamName = models.CharField(max_length=50, db_column='teamName', help_text="Name of the team")
    teamTricode = models.CharField(max_length=3, db_column='teamTricode', help_text="3-letter team code")
    teamSlug = models.SlugField(max_length=50, db_column='teamSlug', help_text="URL-friendly team name")
    
    # Player information
    personId = models.CharField(max_length=20, db_column='personId', db_index=True, help_text="Player's unique identifier")
    firstName = models.CharField(max_length=50, db_column='firstName', help_text="Player's first name")
    familyName = models.CharField(max_length=50, db_column='familyName', help_text="Player's last name")
    nameI = models.CharField(max_length=5, db_column='nameI', blank=True, help_text="Player's initial name")
    playerSlug = models.SlugField(max_length=100, db_column='playerSlug', help_text="URL-friendly player name")
    position = models.CharField(max_length=10, db_column='position', blank=True, help_text="Player's position")
    comment = models.TextField(db_column='comment', blank=True, help_text="Additional comments")
    jerseyNum = models.CharField(max_length=4, db_column='jerseyNum', blank=True, help_text="Player's jersey number")
    
    # Game statistics
    minutes = models.CharField(db_column='minutes', max_length=20)
    fieldGoalsMade = models.PositiveSmallIntegerField(db_column='fieldGoalsMade', default=0, help_text="Field goals made")
    fieldGoalsAttempted = models.PositiveSmallIntegerField(db_column='fieldGoalsAttempted', default=0, help_text="Field goals attempted")
    fieldGoalsPercentage = models.FloatField(db_column='fieldGoalsPercentage', null=True, blank=True, help_text="Field goal percentage")
    
    threePointersMade = models.PositiveSmallIntegerField(db_column='threePointersMade', default=0, help_text="3-pointers made")
    threePointersAttempted = models.PositiveSmallIntegerField(db_column='threePointersAttempted', default=0, help_text="3-pointers attempted")
    threePointersPercentage = models.FloatField(db_column='threePointersPercentage', null=True, blank=True, help_text="3-point percentage")
    
    freeThrowsMade = models.PositiveSmallIntegerField(db_column='freeThrowsMade', default=0, help_text="Free throws made")
    freeThrowsAttempted = models.PositiveSmallIntegerField(db_column='freeThrowsAttempted', default=0, help_text="Free throws attempted")
    freeThrowsPercentage = models.FloatField(db_column='freeThrowsPercentage', null=True, blank=True, help_text="Free throw percentage")
    
    reboundsOffensive = models.PositiveSmallIntegerField(db_column='reboundsOffensive', default=0, help_text="Offensive rebounds")
    reboundsDefensive = models.PositiveSmallIntegerField(db_column='reboundsDefensive', default=0, help_text="Defensive rebounds")
    reboundsTotal = models.PositiveSmallIntegerField(db_column='reboundsTotal', default=0, help_text="Total rebounds")
    
    assists = models.PositiveSmallIntegerField(db_column='assists', default=0, help_text="Number of assists")
    steals = models.PositiveSmallIntegerField(db_column='steals', default=0, help_text="Number of steals")
    blocks = models.PositiveSmallIntegerField(db_column='blocks', default=0, help_text="Number of blocks")
    turnovers = models.PositiveSmallIntegerField(db_column='turnovers', default=0, help_text="Number of turnovers")
    foulsPersonal = models.PositiveSmallIntegerField(db_column='foulsPersonal', default=0, help_text="Number of personal fouls")
    points = models.PositiveSmallIntegerField(db_column='points', default=0, help_text="Total points scored")
    plusMinusPoints = models.SmallIntegerField(db_column='plusMinusPoints', default=0, help_text="Plus/minus points")

    class Meta:
        db_table = "player_per_game_stats"
        managed = False

    def __str__(self):
        return f"{self.firstName} {self.familyName} - {self.teamTricode} - {self.gameId}"
    
    def save(self, *args, **kwargs):
        # Calculate percentages if not provided
        if self.fieldGoalsAttempted > 0 and self.fieldGoalsPercentage is None:
            self.fieldGoalsPercentage = round((self.fieldGoalsMade / self.fieldGoalsAttempted) * 100, 1)
            
        if self.threePointersAttempted > 0 and self.threePointersPercentage is None:
            self.threePointersPercentage = round((self.threePointersMade / self.threePointersAttempted) * 100, 1)
            
        if self.freeThrowsAttempted > 0 and self.freeThrowsPercentage is None:
            self.freeThrowsPercentage = round((self.freeThrowsMade / self.freeThrowsAttempted) * 100, 1)
            
        # Calculate total rebounds if not provided
        if self.reboundsTotal == 0:
            self.reboundsTotal = self.reboundsOffensive + self.reboundsDefensive
            
        super().save(*args, **kwargs)
