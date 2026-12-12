using System.Collections;
using UnityEngine;
using TheLastHope.Dialogues;
using TheLastHope.Player;

namespace TheLastHope.Puzzles
{
    public class PlantTerminal : MonoBehaviour
    {

        [SerializeField] private Dialogue dialogueWithoutKey;
        [SerializeField] private Dialogue dialogueWhenComplete;
        [SerializeField] private YesOrNoText yesOrNoText;
        [SerializeField] private Password password;
        private GameObject eIcon;
        private Animator eIconAnim;
        public Animator terminalAnim;
        private AudioSource audioSource;
        private bool isInsideTerminal;
        private bool keyInTerminal;
        [SerializeField] private bool playerHasKey;
        private CharacterControl player;
        private YesOrNoManager yesOrNoManager;
        private PasswordManager passwordManager;
        private DialogueManager dialogueManager;
        void Start()
        {
            player = FindAnyObjectByType<CharacterControl>();
            yesOrNoManager = FindAnyObjectByType<YesOrNoManager>();
            passwordManager = FindAnyObjectByType<PasswordManager>();
            dialogueManager = FindAnyObjectByType<DialogueManager>();
            audioSource = GetComponent<AudioSource>();
            eIcon = GameObject.Find("Player").transform.GetChild(1).gameObject;
            terminalAnim = GetComponent<Animator>();
            eIconAnim = eIcon.GetComponent<Animator>();
            keyInTerminal = false;
        }
        public void TriggerTerminalDialogueWithoutKey()
        {
            dialogueManager.StartDialogue(dialogueWithoutKey);
        }
        public void TriggerTerminalDialogueWhenComplete()
        {
            dialogueManager.StartDialogue(dialogueWhenComplete);
        }
        public void TriggerTerminalChoice()
        {
            yesOrNoManager.StartYesOrNo(yesOrNoText);
        }
        public void TriggerTerminalPassword()
        {
            passwordManager.StartPassword(password);
        }
        void Update()
        {
            audioSource.volume = PlayerPrefs.GetFloat(PrefsKeys.EffectsVolume, 1);
            if (player.HasItem("Key"))
            {
                playerHasKey = true;
            }
            else
            {
                playerHasKey = false;
            }
            if (isInsideTerminal)
            {
                eIcon.SetActive(true);
                if (yesOrNoManager.isInYesOrNo && yesOrNoManager.yes == true && yesOrNoManager.no == false && playerHasKey && !keyInTerminal)
                {
                    player.RemoveItem("Key");
                    terminalAnim.SetBool("keyInside", true);
                    terminalAnim.SetBool("passwordCorrect", false);
                    keyInTerminal = true;
                    audioSource.Play();
                }
                else
                {
                    if (passwordManager.passwording && passwordManager.rightPassword && keyInTerminal)
                    {
                        terminalAnim.SetBool("passwordCorrect", true);
                        Destroy(GameObject.Find("Water"));
                        audioSource.Stop();
                    }
                }
                if (Input.GetKeyDown(KeyCode.E) && !player.talking)
                {
                    eIconAnim.SetTrigger("triggered");
                    if (!playerHasKey && !keyInTerminal)
                    {
                        TriggerTerminalDialogueWithoutKey();
                    }
                    else
                    {
                        if (playerHasKey && !keyInTerminal)
                        {
                            TriggerTerminalChoice();
                        }
                    }
                    if (keyInTerminal && !terminalAnim.GetBool("passwordCorrect"))
                    {
                        TriggerTerminalPassword();
                    }
                    else
                    {
                        if (terminalAnim.GetBool("passwordCorrect"))
                        {
                            TriggerTerminalDialogueWhenComplete();
                        }
                    }
                }
            }
        }
        void OnTriggerEnter2D(Collider2D other)
        {
            if (other.gameObject.CompareTag(Tags.Player))
            {
                isInsideTerminal = true;
            }
        }
        void OnTriggerExit2D(Collider2D other)
        {
            if (other.gameObject.CompareTag(Tags.Player))
            {
                isInsideTerminal = false;
                eIcon.SetActive(false);
            }
        }
    }
}
