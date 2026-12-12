using System.Collections;
using UnityEngine;
using TheLastHope.Player;

namespace TheLastHope.Dialogues
{
    public class DialogueTrigger : MonoBehaviour
    {

        public Dialogue dialogue;
        private GameObject eIcon;
        private Animator eIconAnim;
        private bool alreadyShowed = false;
        private bool isInsideTextItem;

        public void TriggerDialogue()
        {
            FindAnyObjectByType<DialogueManager>().StartDialogue(dialogue);
        }
        void Start()
        {
            eIcon = GameObject.Find("Player").transform.GetChild(1).gameObject;
            eIconAnim = eIcon.GetComponent<Animator>();
        }
        void Update()
        {
            if (isInsideTextItem)
            {
                eIcon.SetActive(true);
                if (Input.GetKeyDown(KeyCode.E) && !FindAnyObjectByType<CharacterControl>().talking)
                {
                    if (!FindAnyObjectByType<CharacterControl>().talking)
                        eIconAnim.SetTrigger("triggered");
                    TriggerDialogue();
                }
            }
        }

        void OnTriggerEnter2D(Collider2D other)
        {
            if (other.gameObject.CompareTag(Tags.Player) && !alreadyShowed && !this.gameObject.CompareTag(Tags.TextItem))
            {
                TriggerDialogue();
                alreadyShowed = true;
            }
            else
            {
                if (other.gameObject.CompareTag(Tags.Player) && this.gameObject.CompareTag(Tags.TextItem))
                {
                    isInsideTextItem = true;
                }
            }
        }
        void OnTriggerExit2D(Collider2D other)
        {
            if (other.gameObject.CompareTag(Tags.Player) && this.gameObject.CompareTag(Tags.TextItem))
            {
                isInsideTextItem = false;
                eIcon.SetActive(false);
            }
        }
    }
}
