// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

/// @title AchievementRegistry
/// @notice Stores tamper-proof SHA-256 hashes of student achievements
///         (e.g. "concept mastered"). No personal data, source code,
///         or submission history is ever written on-chain - only the
///         deterministic hash of the achievement record. Anyone can
///         re-hash the original data off-chain and compare it against
///         what's stored here to verify nothing was altered.
contract AchievementRegistry {

    mapping(uint256 => bytes32) private achievementHashes;
    mapping(uint256 => uint256) private achievementTimestamps;

    uint256 public achievementCount;

    event AchievementRecorded(
        uint256 indexed achievementId,
        bytes32 achievementHash,
        uint256 timestamp
    );

    /// @notice Records a new achievement hash on-chain.
    /// @param _achievementHash SHA-256 hash of
    ///        (user_id + concept_id + mastery + achievement_type + timestamp)
    /// @return achievementId The on-chain id assigned to this record.
    function recordAchievement(bytes32 _achievementHash) external returns (uint256) {
        achievementCount += 1;

        achievementHashes[achievementCount] = _achievementHash;
        achievementTimestamps[achievementCount] = block.timestamp;

        emit AchievementRecorded(achievementCount, _achievementHash, block.timestamp);

        return achievementCount;
    }

    /// @notice Reads back a previously recorded achievement.
    function getAchievement(uint256 _id) external view returns (bytes32, uint256) {
        return (achievementHashes[_id], achievementTimestamps[_id]);
    }
}
