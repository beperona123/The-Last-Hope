using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using TheLastHope.Player;

namespace TheLastHope.Save
{
[System.Serializable]

public class PlayerData
{
	public string lastCheckpoint;
	public PlayerData(CharacterControl characterControl)
	{
		lastCheckpoint = characterControl.lastCheckpoint;
	}
	
}
}
