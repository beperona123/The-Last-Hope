using System.Collections;
using System.Collections.Generic;
using UnityEngine;

namespace TheLastHope.World
{
public class ObjectDestroy : MonoBehaviour 
{
	void OnTriggerEnter2D(Collider2D other)
	{
		if(other.gameObject.tag == "Player")
		{
			Destroy(this.gameObject);
		}
	}
}
}
