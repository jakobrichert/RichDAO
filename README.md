# RichDAO - Algorand DAO Platform

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-3.2+-green.svg)](https://www.djangoproject.com/)
[![Algorand](https://img.shields.io/badge/Algorand-Blockchain-black.svg)](https://www.algorand.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A comprehensive Decentralized Autonomous Organization (DAO) platform built on the Algorand blockchain. RichDAO enables users to create and manage DAOs, submit proposals, vote on governance decisions, and create bounties - all powered by Algorand's fast and secure blockchain technology.

## Features

### Core DAO Functionality
- **Create DAOs**: Establish your own decentralized organization with custom parameters
- **Member Management**: Join DAOs and track membership with Algorand wallet addresses
- **Governance**: Democratic decision-making through on-chain proposals

### Proposal & Voting System
- **Create Proposals**: Submit governance proposals for DAO consideration
- **Voting Mechanism**: Members vote for or against proposals using their Algorand wallets
- **Automatic Resolution**: Proposals automatically resolve based on vote counts and deadlines
- **Vote Tracking**: Complete audit trail of all votes cast

### Bounty System
- **Create Bounties**: Post rewards for tasks and contributions
- **Multiple Currencies**: Support for ALGO and other Algorand assets
- **Status Tracking**: Monitor bounty progress from open to completion

### Algorand Asset Creation
- **Smart Assets**: Create and manage Algorand Standard Assets (ASAs)
- **Full Configuration**: Support for all ASA parameters (manager, reserve, freeze, clawback)
- **Blockchain Integration**: Direct interaction with Algorand testnet/mainnet

## Tech Stack

- **Backend**: Django 3.2+
- **Blockchain**: Algorand (via py-algorand-sdk)
- **Database**: SQLite (development) / PostgreSQL (production ready)
- **Frontend**: HTML5, CSS3, Modern responsive design
- **Cryptography**: Algorand native encryption

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Git

### Setup Instructions

1. **Clone the Repository**
```bash
git clone https://github.com/jakobrichert/RichDAO.git
cd RichDAO
```

2. **Create Virtual Environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

4. **Environment Configuration**
```bash
cp .env.example .env
# Edit .env with your configuration
```

Required environment variables:
- `SECRET_KEY`: Django secret key (generate a new one for production)
- `DEBUG`: Set to `False` in production
- `ALGOD_ADDRESS`: Algorand node address (default: testnet)
- `ALGOD_TOKEN`: Algorand API token (leave empty for public nodes)

5. **Database Setup**
```bash
cd RichDAO
python manage.py makemigrations
python manage.py migrate
```

6. **Create Admin User** (Optional)
```bash
python manage.py createsuperuser
```

7. **Run Development Server**
```bash
python manage.py runserver
```

Visit `http://localhost:8000` to access RichDAO!

## Usage Guide

### Creating a DAO
1. Navigate to "Create DAO" in the navigation menu
2. Fill in DAO details:
   - Name (unique identifier)
   - Description
   - Creator wallet address (Algorand address)
   - Treasury wallet (optional)
   - Logo image URL (optional)
3. Submit to create your DAO

### Joining a DAO
1. Browse DAOs on the homepage
2. Click "Join" on any DAO
3. Enter your Algorand wallet address
4. Optionally provide a display name

### Creating Proposals
1. Navigate to your DAO's detail page
2. Click "Create Proposal"
3. Fill in proposal details:
   - Proposal name
   - Description
   - Proposer wallet address
   - Voting deadline (in days)
4. Submit to create the proposal

### Voting on Proposals
1. View proposal details
2. Enter your Algorand wallet address
3. Click "Vote For" or "Vote Against"
4. Each wallet can only vote once per proposal

### Creating Bounties
1. Go to your DAO's page
2. Click "Create Bounty"
3. Specify:
   - Bounty name and description
   - Reward amount
   - Currency (ALGO or custom token)
4. Submit to post the bounty

## Architecture

### Database Models

**DAO Model**
- Stores DAO metadata, creator info, and statistics
- Tracks member count and proposal count

**Member Model**
- Links Algorand wallets to DAOs
- Supports admin roles

**Proposal Model**
- Manages governance proposals
- Tracks vote counts and status

**Vote Model**
- Records individual votes on proposals
- Enforces one-vote-per-wallet rule

**Bounty Model**
- Manages task bounties
- Supports multiple reward currencies

**Asset Model**
- Represents Algorand Standard Assets
- Stores ASA configuration

### URL Structure
```
/                                  # Homepage (DAO list)
/dao/create/                       # Create new DAO
/dao/<id>/                         # DAO detail page
/dao/<id>/join/                    # Join DAO
/dao/<id>/proposal/create/         # Create proposal
/proposal/<id>/                    # Proposal detail & voting
/dao/<id>/bounty/create/           # Create bounty
/bounties/                         # Browse all open bounties
/assets/                           # View Algorand assets
/assets/create/                    # Create new ASA
```

## Development

### Project Structure
```
RichDAO/
├── RichDAO/
│   ├── RichDAO/          # Project settings
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── mainapp/          # Main application
│   │   ├── models.py     # Database models
│   │   ├── views.py      # View logic
│   │   ├── forms.py      # Form definitions
│   │   ├── urls.py       # URL routing
│   │   ├── admin.py      # Admin interface
│   │   ├── helpers.py    # Algorand integration
│   │   ├── templates/    # HTML templates
│   │   └── static/       # CSS, JS, images
│   └── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

### Running Tests
```bash
python manage.py test
```

### Admin Interface
Access at `http://localhost:8000/admin` with superuser credentials.

## Algorand Integration

RichDAO uses the Algorand Python SDK to interact with the blockchain:

- **Network**: Configured via `ALGOD_ADDRESS` (default: testnet)
- **Asset Creation**: Creates ASAs on-chain
- **Wallet Integration**: Validates Algorand addresses
- **Future**: Direct on-chain voting and treasury management

## Security Considerations

⚠️ **IMPORTANT**: This project is for development and demonstration purposes.

Before production deployment:
1. Set `DEBUG=False` in settings
2. Use a strong, unique `SECRET_KEY`
3. Configure HTTPS
4. Set up proper CORS and CSRF protection
5. Use environment variables for all secrets
6. Implement rate limiting
7. Add wallet signature verification for votes
8. Audit smart contracts if deploying on-chain governance

## Roadmap

- [ ] Algorand wallet connect integration (MyAlgo, PeraWallet)
- [ ] On-chain voting via Algorand smart contracts
- [ ] Treasury management with multisig
- [ ] NFT membership tokens
- [ ] Proposal execution automation
- [ ] Discord/Telegram notifications
- [ ] Mobile-responsive enhancements
- [ ] React frontend migration
- [ ] Proposal templates
- [ ] Advanced governance models (quadratic voting, etc.)

## License

This project incorporates code from [algodjango](https://github.com/ipaleka/algodjango) by ipaleka.
Original license: [MIT License](https://github.com/ipaleka/algodjango/blob/main/LICENSE)

RichDAO is released under the MIT License. See LICENSE file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## Acknowledgments

- Originally developed for the [Gitcoin Algorand Bounty](https://gitcoin.co/issue/algorandfoundation/grow-algorand/133/100027513)
- Inspired by [AstroDAO](https://astrodao.com/)
- Built with [Django](https://www.djangoproject.com/) and [Algorand](https://www.algorand.com/)
- Based on code from [algodjango](https://github.com/ipaleka/algodjango)

## Contact

Jakob Richert - [@jakobrichert](https://github.com/jakobrichert)

Project Link: [https://github.com/jakobrichert/RichDAO](https://github.com/jakobrichert/RichDAO)

---

**Built with ❤️ for the Algorand community**
