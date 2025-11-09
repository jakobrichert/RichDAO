from django.contrib import messages
from django.http import Http404
from django.shortcuts import redirect, render, get_object_or_404
from django.db.models import Q
from django.utils import timezone

from .forms import (
    CreateAssetForm, CreateDAOForm, JoinDAOForm,
    CreateProposalForm, CreateBountyForm, VoteForm
)
from .helpers import add_asset
from .models import Asset, DAO, Member, Proposal, Vote, Bounty


def index(request):
    """Homepage showing all DAOs."""
    daos = DAO.objects.all()
    recent_proposals = Proposal.objects.filter(status='active').order_by('-created_at')[:5]
    context = {
        "daos": daos,
        "recent_proposals": recent_proposals,
    }
    return render(request, "mainapp/index.html", context)


def create_dao(request):
    """Create a new DAO."""
    if request.method == "POST":
        form = CreateDAOForm(request.POST)
        if form.is_valid():
            dao = form.save()

            # Automatically add creator as first member and admin
            Member.objects.create(
                dao=dao,
                wallet=dao.creator_wallet,
                is_admin=True
            )

            messages.success(request, f"DAO '{dao.name}' has been successfully created!")
            return redirect('dao_detail', dao_id=dao.id)
    else:
        form = CreateDAOForm()

    context = {"form": form}
    return render(request, "mainapp/create_dao.html", context)


def dao_detail(request, dao_id):
    """Display details of a specific DAO."""
    dao = get_object_or_404(DAO, id=dao_id)
    members = dao.members.all()
    proposals = dao.proposals.all()
    bounties = dao.bounties.all()

    context = {
        "dao": dao,
        "members": members,
        "proposals": proposals,
        "bounties": bounties,
    }
    return render(request, "mainapp/dao_detail.html", context)


def join_dao(request, dao_id):
    """Join a DAO."""
    dao = get_object_or_404(DAO, id=dao_id)

    if request.method == "POST":
        form = JoinDAOForm(request.POST)
        if form.is_valid():
            member = form.save(commit=False)
            member.dao = dao

            # Check if already a member
            if Member.objects.filter(dao=dao, wallet=member.wallet).exists():
                messages.error(request, "This wallet is already a member of this DAO!")
            else:
                member.save()
                dao.member_count += 1
                dao.save()
                messages.success(request, f"Successfully joined {dao.name}!")
                return redirect('dao_detail', dao_id=dao.id)
    else:
        form = JoinDAOForm()

    context = {"form": form, "dao": dao}
    return render(request, "mainapp/join_dao.html", context)


def create_proposal(request, dao_id):
    """Create a new proposal for a DAO."""
    dao = get_object_or_404(DAO, id=dao_id)

    if request.method == "POST":
        form = CreateProposalForm(request.POST)
        if form.is_valid():
            proposal = form.save(commit=False)
            proposal.dao = dao
            proposal.save()

            dao.proposal_count += 1
            dao.save()

            messages.success(request, "Proposal created successfully!")
            return redirect('proposal_detail', proposal_id=proposal.id)
    else:
        form = CreateProposalForm()

    context = {"form": form, "dao": dao}
    return render(request, "mainapp/create_proposal.html", context)


def proposal_detail(request, proposal_id):
    """Display proposal details and handle voting."""
    proposal = get_object_or_404(Proposal, id=proposal_id)
    votes = proposal.votes.all()

    # Check if proposal deadline has passed
    if timezone.now() > proposal.deadline and proposal.status == 'active':
        if proposal.votes_for > proposal.votes_against:
            proposal.status = 'passed'
        else:
            proposal.status = 'rejected'
        proposal.save()

    if request.method == "POST":
        form = VoteForm(request.POST)
        if form.is_valid():
            wallet = form.cleaned_data['voter_wallet']
            vote_choice = form.cleaned_data.get('vote_choice', False)

            # Check if already voted
            if Vote.objects.filter(proposal=proposal, voter_wallet=wallet).exists():
                messages.error(request, "You have already voted on this proposal!")
            elif proposal.status != 'active':
                messages.error(request, "This proposal is no longer active!")
            else:
                Vote.objects.create(
                    proposal=proposal,
                    voter_wallet=wallet,
                    vote_choice=vote_choice
                )

                if vote_choice:
                    proposal.votes_for += 1
                else:
                    proposal.votes_against += 1
                proposal.save()

                messages.success(request, "Vote recorded successfully!")
                return redirect('proposal_detail', proposal_id=proposal.id)
    else:
        form = VoteForm()

    context = {
        "proposal": proposal,
        "votes": votes,
        "form": form,
    }
    return render(request, "mainapp/proposal_detail.html", context)


def create_bounty(request, dao_id):
    """Create a new bounty for a DAO."""
    dao = get_object_or_404(DAO, id=dao_id)

    if request.method == "POST":
        form = CreateBountyForm(request.POST)
        if form.is_valid():
            bounty = form.save(commit=False)
            bounty.dao = dao
            bounty.save()

            messages.success(request, "Bounty created successfully!")
            return redirect('dao_detail', dao_id=dao.id)
    else:
        form = CreateBountyForm()

    context = {"form": form, "dao": dao}
    return render(request, "mainapp/create_bounty.html", context)


def bounty_list(request):
    """Display all bounties."""
    bounties = Bounty.objects.filter(status='open')
    context = {"bounties": bounties}
    return render(request, "mainapp/bounty_list.html", context)


def assets(request):
    """Display all the created assets."""
    assets = Asset.objects.all()
    context = {"assets": assets}
    return render(request, "mainapp/assets.html", context)


def create_asset(request):
    """Create Algorand asset from the form data."""
    if request.method == "POST":
        form = CreateAssetForm(request.POST)
        if form.is_valid():
            asset_id, error_description = add_asset(form.cleaned_data)
            if error_description == "":
                asset = form.save(commit=False)
                asset.asset_id = asset_id
                asset.save()

                message = f"Asset {form.cleaned_data['name']} has been successfully created!"
                messages.success(request, message)
                return redirect("assets")

            form.add_error(None, error_description)
    else:
        form = CreateAssetForm()

    context = {"form": form}
    return render(request, "mainapp/create_asset.html", context)




















