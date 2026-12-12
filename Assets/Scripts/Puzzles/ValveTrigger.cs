using System.Collections;
using UnityEngine;
using TheLastHope.Player;

namespace TheLastHope.Puzzles
{
    public class ValveTrigger : MonoBehaviour
    {

        private Animator valveAnim;
        private GameObject eIcon;
        private Animator eIconAnim;
        [SerializeField] private YesOrNoText choiceIfRight;
        [SerializeField] private YesOrNoText choiceIfLeft;
        [SerializeField] private bool insideValveTrigger;
        private bool inRightChoice;
        private PlantTerminal plantTerminal;
        private YesOrNoManager yesOrNoManager;
        private CharacterControl player;
        private ValveController valveController;
        void Start()
        {
            plantTerminal = FindAnyObjectByType<PlantTerminal>();
            yesOrNoManager = FindAnyObjectByType<YesOrNoManager>();
            player = FindAnyObjectByType<CharacterControl>();
            valveController = FindAnyObjectByType<ValveController>();
            eIcon = GameObject.Find("Player").transform.GetChild(1).gameObject;
            eIconAnim = eIcon.GetComponent<Animator>();
            valveAnim = GetComponent<Animator>();
            insideValveTrigger = false;
            valveAnim.SetBool("leftTurn", false);
            valveAnim.SetBool("rightTurn", false);
        }
        public void TriggerChoiceIfLeft()
        {
            yesOrNoManager.StartYesOrNo(choiceIfLeft);
        }
        public void TriggerChoiceIfRight()
        {
            yesOrNoManager.StartYesOrNo(choiceIfRight);
        }


        void Update()
        {

            if (insideValveTrigger && plantTerminal.terminalAnim.GetBool("passwordCorrect"))
            {
                eIcon.SetActive(true);
                if (yesOrNoManager.isInYesOrNo)
                {
                    if (inRightChoice)
                    {
                        if (yesOrNoManager.yes)
                        {
                            valveAnim.SetBool("leftTurn", false);
                            valveAnim.SetBool("rightTurn", true);
                        }
                    }
                    else
                    {
                        if (yesOrNoManager.yes)
                        {
                            valveAnim.SetBool("leftTurn", true);
                            valveAnim.SetBool("rightTurn", false);
                        }
                    }
                }

                if (Input.GetKeyDown(KeyCode.E) && !player.talking)
                {
                    eIconAnim.SetTrigger("triggered");
                    if (!valveAnim.GetBool("leftTurn") && !valveAnim.GetBool("rightTurn"))
                    {
                        TriggerChoiceIfRight();
                        inRightChoice = true;
                    }
                    else
                    {
                        if (!valveAnim.GetBool("leftTurn") && valveAnim.GetBool("rightTurn"))
                        {
                            TriggerChoiceIfLeft();
                            inRightChoice = false;
                        }
                        else
                        {
                            if (valveAnim.GetBool("leftTurn") && !valveAnim.GetBool("rightTurn"))
                            {
                                TriggerChoiceIfRight();
                                inRightChoice = true;
                            }
                        }
                    }
                }
            }
        }
        void OnTriggerEnter2D(Collider2D other)
        {
            if (other.gameObject.CompareTag(Tags.Player) && !valveController.valveComplete)
            {
                insideValveTrigger = true;
            }
        }
        void OnTriggerExit2D(Collider2D other)
        {
            if (other.gameObject.CompareTag(Tags.Player))
            {
                insideValveTrigger = false;
                eIcon.SetActive(false);
            }
        }
    }
}
