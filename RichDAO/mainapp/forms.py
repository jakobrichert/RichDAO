from algosdk.constants import address_len, mnemonic_len, note_max_length
from algosdk.encoding import is_valid_address
from django import forms
from django.core.exceptions import ValidationError
from django.forms.fields import CharField
from django.utils import timezone
from datetime import timedelta

from .models import Asset, DAO, Proposal, Bounty, Member




class CreateAssetForm(forms.models.ModelForm):
    """Django model form for creating Algorand assets."""

    passphrase = CharField(required=False)

    class Meta:
        model = Asset
        fields = (
            "creator",
            "name",
            "unit",
            "total",
            "decimals",
            "frozen",
            "url",
            "metadata",
            "manager",
            "reserve",
            "freeze",
            "clawback",
        )

    def _clean_address(self, field):
        """Base method for validation of fields holding Algorand address."""
        data = self.cleaned_data[field]
        if data != "" and not is_valid_address(data):
            raise ValidationError("Provided value is not a valid Algorand address!")
        return data

    def clean_creator(self):
        return self._clean_address("creator")

    def clean_manager(self):
        return self._clean_address("manager")

    def clean_reserve(self):
        return self._clean_address("reserve")

    def clean_freeze(self):
        return self._clean_address("freeze")

    def clean_clawback(self):
        return self._clean_address("clawback")


class CreateDAOForm(forms.ModelForm):
    """Django form for creating DAOs."""

    class Meta:
        model = DAO
        fields = ('name', 'description', 'creator_wallet', 'image', 'treasury_wallet')
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }

    def clean_creator_wallet(self):
        data = self.cleaned_data['creator_wallet']
        if not is_valid_address(data):
            raise ValidationError("Provided value is not a valid Algorand address!")
        return data

    def clean_treasury_wallet(self):
        data = self.cleaned_data['treasury_wallet']
        if data and not is_valid_address(data):
            raise ValidationError("Provided value is not a valid Algorand address!")
        return data


class JoinDAOForm(forms.ModelForm):
    """Django form for joining a DAO."""

    class Meta:
        model = Member
        fields = ('wallet', 'name')

    def clean_wallet(self):
        data = self.cleaned_data['wallet']
        if not is_valid_address(data):
            raise ValidationError("Provided value is not a valid Algorand address!")
        return data


class CreateProposalForm(forms.ModelForm):
    """Django form for creating proposals."""

    days_until_deadline = forms.IntegerField(
        min_value=1,
        max_value=30,
        initial=7,
        help_text="Number of days until voting deadline"
    )

    class Meta:
        model = Proposal
        fields = ('proposal_name', 'proposal_description', 'proposer_wallet', 'proposer_name')
        widgets = {
            'proposal_description': forms.Textarea(attrs={'rows': 6}),
        }

    def clean_proposer_wallet(self):
        data = self.cleaned_data['proposer_wallet']
        if not is_valid_address(data):
            raise ValidationError("Provided value is not a valid Algorand address!")
        return data

    def save(self, commit=True):
        proposal = super().save(commit=False)
        days = self.cleaned_data.get('days_until_deadline', 7)
        proposal.deadline = timezone.now() + timedelta(days=days)
        if commit:
            proposal.save()
        return proposal


class CreateBountyForm(forms.ModelForm):
    """Django form for creating bounties."""

    class Meta:
        model = Bounty
        fields = ('name', 'description', 'reward', 'currency')
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }


class VoteForm(forms.Form):
    """Form for voting on proposals."""

    voter_wallet = forms.CharField(max_length=address_len)
    vote_choice = forms.BooleanField(required=False)

    def clean_voter_wallet(self):
        data = self.cleaned_data['voter_wallet']
        if not is_valid_address(data):
            raise ValidationError("Provided value is not a valid Algorand address!")
        return data
