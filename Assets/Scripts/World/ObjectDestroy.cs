using System.Collections;
using UnityEngine;

namespace TheLastHope.World
{
    public class ObjectDestroy : MonoBehaviour
    {
        void OnTriggerEnter2D(Collider2D other)
        {
            if (other.gameObject.CompareTag(Tags.Player))
            {
                Destroy(this.gameObject);
            }
        }
    }
}
