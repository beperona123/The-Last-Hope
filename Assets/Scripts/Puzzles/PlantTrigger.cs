using System.Collections;
using UnityEngine;

namespace TheLastHope.Puzzles
{
    public class PlantTrigger : MonoBehaviour
    {
        private Animator plantAnim;

        void Start()
        {
            plantAnim = GetComponent<Animator>();
            plantAnim.SetBool("visible", true);
        }

        void OnTriggerEnter2D(Collider2D other)
        {
            if (other.gameObject.CompareTag(Tags.Player) || other.gameObject.layer == LayerMask.NameToLayer("Player"))
            {
                plantAnim.SetBool("visible", false);
            }
        }
        void OnTriggerExit2D(Collider2D other)
        {
            if (other.gameObject.CompareTag(Tags.Player) || other.gameObject.layer == LayerMask.NameToLayer("Player"))
            {

                plantAnim.SetBool("visible", true);
            }
        }
    }
}
