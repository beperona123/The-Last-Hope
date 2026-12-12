using System.Collections;
using UnityEngine;

namespace TheLastHope.Puzzles
{
    public class MetalBoxActive : MonoBehaviour
    {
        void Update()
        {
            if (GameObject.Find("Plant Terminal").GetComponent<Animator>().GetBool("passwordCorrect"))
            {
                transform.gameObject.tag = "ObjMover";
            }

        }
    }
}
