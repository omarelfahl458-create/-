def build_contract(client, provider, service, price, duration):
    return f"""
CONTRACT AGREEMENT

Provider: {provider}
Client: {client}

Service:
{service}

Price:
{price}

Duration:
{duration} days

TERMS:
- Work must be delivered on time
- Client must provide required info
- No refund after start
- Extra changes are paid
- Delay extends deadline

This contract is legally binding.
"""