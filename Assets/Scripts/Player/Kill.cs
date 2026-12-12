using System.Collections;
using UnityEngine;

namespace TheLastHope.Player
{
    public class Kill : MonoBehaviour
    {

        void OnCollisionEnter2D(Collision2D col)
        {

            if (col.transform.CompareTag(Tags.ObjMover))
            {
                Destroy(col.gameObject);
            }
        }
    }
}
