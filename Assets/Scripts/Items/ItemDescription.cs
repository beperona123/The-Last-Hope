using System.Collections;
using UnityEngine;
using TheLastHope.Dialogues;

namespace TheLastHope.Items
{
    public class ItemDescription : MonoBehaviour
    {

        public Dialogue description;
        public void TriggerDescription()
        {
            FindAnyObjectByType<DialogueManager>().StartDialogue(description);
        }
    }
}
