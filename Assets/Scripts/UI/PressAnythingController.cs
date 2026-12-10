using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace TheLastHope.UI
{
public class PressAnythingController : MonoBehaviour 
{
	void Update () 
	{
		if(Input.anyKey)
		{
			SceneManager.LoadScene("MainMenu");
		}
	}
}
}
