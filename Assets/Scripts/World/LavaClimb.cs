using System.Collections;
using UnityEngine;

namespace TheLastHope.World
{
    public class LavaClimb : MonoBehaviour
    {
        private Animator lavaClimbAnim;
        void Start()
        {
            lavaClimbAnim = GetComponent<Animator>();
        }

        void OnTriggerEnter2D(Collider2D other)
        {
            if (other.gameObject.CompareTag(Tags.Player))
            {
                lavaClimbAnim.SetTrigger("lavaUp");
            }
        }
    }
}
