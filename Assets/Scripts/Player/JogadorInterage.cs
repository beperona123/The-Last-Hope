using System.Collections;
using System.Collections.Generic;
using UnityEngine;

namespace TheLastHope.Player
{
public class JogadorInterage : MonoBehaviour
{
   public bool EstaInteragindo { get; set; }

    // Update is called once per frame
    void Update()
    {
        if(Input.GetKeyDown("Interage"))
        {
            EstaInteragindo = true;
        }
        else
        {
            EstaInteragindo = false;
        }
    }
}
}
