from django.contrib import admin
from .models import Asset, DAO, Member, Proposal, Vote, Bounty


@admin.register(DAO)
class DAOAdmin(admin.ModelAdmin):
    list_display = ('name', 'creator_wallet', 'member_count', 'proposal_count', 'created_at')
    search_fields = ('name', 'creator_wallet')
    list_filter = ('created_at',)


@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ('wallet', 'name', 'dao', 'is_admin', 'joined_at')
    search_fields = ('wallet', 'name', 'dao__name')
    list_filter = ('is_admin', 'joined_at')


@admin.register(Proposal)
class ProposalAdmin(admin.ModelAdmin):
    list_display = ('proposal_name', 'dao', 'proposer_wallet', 'status', 'votes_for', 'votes_against', 'created_at')
    search_fields = ('proposal_name', 'proposer_wallet', 'dao__name')
    list_filter = ('status', 'created_at')


@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ('proposal', 'voter_wallet', 'vote_choice', 'voted_at')
    search_fields = ('voter_wallet', 'proposal__proposal_name')
    list_filter = ('vote_choice', 'voted_at')


@admin.register(Bounty)
class BountyAdmin(admin.ModelAdmin):
    list_display = ('name', 'dao', 'reward', 'currency', 'status', 'created_at')
    search_fields = ('name', 'dao__name')
    list_filter = ('status', 'created_at')


@admin.register(Asset)
class AssetAdmin(admin.ModelAdmin):
    list_display = ('name', 'asset_id', 'creator', 'total', 'created')
    search_fields = ('name', 'creator', 'asset_id')
    list_filter = ('created',)
