import json
import os

from web3 import Web3

from ..config import (
    WEB3_PROVIDER_URL,
    CONTRACT_ADDRESS,
    DEPLOYER_PRIVATE_KEY,
    CHAIN_ID,
)

_ABI_PATH = os.path.join(
    os.path.dirname(__file__),
    "..",
    "contracts",
    "AchievementRegistry_abi.json"
)

with open(_ABI_PATH) as f:
    CONTRACT_ABI = json.load(f)


def _get_web3():

    if not WEB3_PROVIDER_URL:
        raise ValueError(
            "WEB3_PROVIDER_URL is not configured in the backend .env file"
        )

    w3 = Web3(Web3.HTTPProvider(WEB3_PROVIDER_URL))

    if not w3.is_connected():
        raise ConnectionError(
            "Could not connect to blockchain node at WEB3_PROVIDER_URL"
        )

    return w3


def _get_contract(w3):

    if not CONTRACT_ADDRESS:
        raise ValueError(
            "CONTRACT_ADDRESS is not configured in the backend .env file"
        )

    return w3.eth.contract(
        address=Web3.to_checksum_address(CONTRACT_ADDRESS),
        abi=CONTRACT_ABI,
    )


def record_achievement_on_chain(achievement_hash_hex: str) -> dict:
    """
    Sends the achievement hash to the AchievementRegistry smart contract
    and waits for the transaction to be mined.

    achievement_hash_hex: a "0x"-prefixed 32-byte hex string (SHA-256 hash).

    Returns: {"tx_hash": str, "block_number": int, "achievement_id_onchain": int|None}
    """

    if not DEPLOYER_PRIVATE_KEY:
        raise ValueError(
            "DEPLOYER_PRIVATE_KEY is not configured in the backend .env file"
        )

    w3 = _get_web3()
    contract = _get_contract(w3)

    account = w3.eth.account.from_key(DEPLOYER_PRIVATE_KEY)

    hex_part = (
        achievement_hash_hex[2:]
        if achievement_hash_hex.startswith("0x")
        else achievement_hash_hex
    )
    achievement_hash_bytes = bytes.fromhex(hex_part)

    nonce = w3.eth.get_transaction_count(account.address)

    txn = contract.functions.recordAchievement(
        achievement_hash_bytes
    ).build_transaction({
        "from": account.address,
        "nonce": nonce,
        "gasPrice": w3.eth.gas_price,
        "chainId": int(CHAIN_ID) if CHAIN_ID else w3.eth.chain_id,
    })

    signed_txn = w3.eth.account.sign_transaction(
        txn, private_key=DEPLOYER_PRIVATE_KEY
    )

    # web3.py v6 uses .rawTransaction, v7 renamed it to .raw_transaction
    raw_tx = getattr(
        signed_txn, "raw_transaction", None
    ) or signed_txn.rawTransaction

    tx_hash = w3.eth.send_raw_transaction(raw_tx)

    receipt = w3.eth.wait_for_transaction_receipt(tx_hash)

    achievement_id = None

    logs = contract.events.AchievementRecorded().process_receipt(receipt)

    if logs:
        achievement_id = logs[0]["args"]["achievementId"]

    return {
        "tx_hash": tx_hash.hex(),
        "block_number": receipt.blockNumber,
        "achievement_id_onchain": achievement_id,
    }
