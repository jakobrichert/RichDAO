from algosdk.constants import address_len, hash_len, max_asset_decimals, metadata_length
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models





class DAO(models.Model):
    """Model class for a DAO object"""

    name = models.CharField(max_length=100, blank=False, unique=True)
    description = models.TextField(blank=True)
    creator_wallet = models.CharField(max_length=address_len, blank=False)
    image = models.URLField(blank=True)
    treasury_wallet = models.CharField(max_length=address_len, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    member_count = models.IntegerField(default=1)
    proposal_count = models.IntegerField(default=0)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "DAO"
        verbose_name_plural = "DAOs"
        ordering = ['-created_at']


class Member(models.Model):
    """Model for DAO members"""

    dao = models.ForeignKey(DAO, on_delete=models.CASCADE, related_name='members')
    wallet = models.CharField(max_length=address_len, blank=False)
    name = models.CharField(max_length=100, blank=True)
    joined_at = models.DateTimeField(auto_now_add=True)
    is_admin = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name or self.wallet[:8]} in {self.dao.name}"

    class Meta:
        unique_together = ['dao', 'wallet']
        ordering = ['-joined_at']


class Proposal(models.Model):
    """Model for DAO proposals"""

    STATUS_CHOICES = [
        ('active', 'Active'),
        ('passed', 'Passed'),
        ('rejected', 'Rejected'),
        ('executed', 'Executed'),
    ]

    dao = models.ForeignKey(DAO, on_delete=models.CASCADE, related_name='proposals')
    proposal_name = models.CharField(max_length=200, blank=False)
    proposal_description = models.TextField(blank=False)
    proposer_wallet = models.CharField(max_length=address_len, blank=False)
    proposer_name = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    votes_for = models.IntegerField(default=0)
    votes_against = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    deadline = models.DateTimeField()

    def __str__(self):
        return f"{self.proposal_name} - {self.dao.name}"

    class Meta:
        ordering = ['-created_at']


class Vote(models.Model):
    """Model for votes on proposals"""

    proposal = models.ForeignKey(Proposal, on_delete=models.CASCADE, related_name='votes')
    voter_wallet = models.CharField(max_length=address_len, blank=False)
    vote_choice = models.BooleanField()  # True for yes, False for no
    voted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Vote on {self.proposal.proposal_name} by {self.voter_wallet[:8]}"

    class Meta:
        unique_together = ['proposal', 'voter_wallet']
        ordering = ['-voted_at']


class Bounty(models.Model):
    """Model for DAO bounties"""

    STATUS_CHOICES = [
        ('open', 'Open'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    dao = models.ForeignKey(DAO, on_delete=models.CASCADE, related_name='bounties')
    name = models.CharField(max_length=200, blank=False)
    description = models.TextField(blank=False)
    reward = models.DecimalField(max_digits=20, decimal_places=6, blank=False)
    currency = models.CharField(max_length=10, blank=False, default='ALGO')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    assignee_wallet = models.CharField(max_length=address_len, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.name} - {self.dao.name}"

    class Meta:
        verbose_name_plural = "Bounties"
        ordering = ['-created_at']








class Asset(models.Model):
    """Model class for Algorand assets."""

    asset_id = models.IntegerField(blank=False)
    
    creator = models.CharField(max_length=address_len, blank=False)
    name = models.CharField(max_length=hash_len, blank=True)
    unit = models.CharField(max_length=8, blank=True)
    total = models.IntegerField(
        blank=False,
        validators=[MinValueValidator(1)],
    )
    decimals = models.IntegerField(
        blank=False,
        validators=[MinValueValidator(0), MaxValueValidator(max_asset_decimals)],
    )
    frozen = models.BooleanField(blank=False, default=False)
    url = models.URLField(blank=True)
    metadata = models.CharField(max_length=metadata_length, blank=True)
    manager = models.CharField(max_length=address_len, blank=True)
    reserve = models.CharField(max_length=address_len, blank=True)
    freeze = models.CharField(max_length=address_len, blank=True)
    clawback = models.CharField(max_length=address_len, blank=True)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Asset's human-readable string representation."""
        return self.name






