using System.Collections;
using UnityEngine;

namespace TheLastHope.World
{
    public class DropItem : MonoBehaviour
    {
        public void Drop()
        {
            foreach (Transform child in transform)
            {
                GameObject.Destroy(child.gameObject);
            }
        }
    }
}
