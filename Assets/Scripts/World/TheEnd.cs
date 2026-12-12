using System.Collections;
using UnityEngine;
using UnityEngine.Video;
using UnityEngine.SceneManagement;
using TheLastHope.Audio;
using TheLastHope.Dialogues;
using TheLastHope.Player;

namespace TheLastHope.World
{
    public class TheEnd : MonoBehaviour
    {

        [SerializeField] private Dialogue dialogueBefore;
        private GameObject eIcon;
        private Animator videoAnim;
        private VideoPlayer endVideo;
        private GameObject videoCanvas;
        private Animator eIconAnim;
        [SerializeField] private bool videoPlayed;
        private bool isInside;
        private bool isInFirst;
        private bool videoStarted;
        void Start()
        {
            videoCanvas = GameObject.Find("Video UI");
            videoAnim = videoCanvas.transform.GetChild(0).GetComponent<Animator>();
            endVideo = videoCanvas.transform.GetChild(0).GetChild(0).GetComponent<VideoPlayer>();
            eIcon = GameObject.Find("Player").transform.GetChild(1).gameObject;
            eIconAnim = eIcon.GetComponent<Animator>();
        }
        public void TriggerDialogueBefore()
        {
            FindAnyObjectByType<DialogueManager>().StartDialogue(dialogueBefore);
        }
        public IEnumerator TriggerVideo()
        {
            MusicTheme theme = FindAnyObjectByType<MusicTheme>();
            if (theme != null)
            {
                theme.Stop();
            }
            FindAnyObjectByType<CharacterControl>().talking = true;
            videoAnim.SetBool("videoUp", true);
            endVideo.Play();
            yield return new WaitForSeconds((float)endVideo.clip.length);
            endVideo.Stop();
            videoAnim.SetBool("videoUp", false);
            FindAnyObjectByType<CharacterControl>().talking = false;
            videoPlayed = true;
        }
        void Update()
        {
            endVideo.SetDirectAudioVolume(0, PlayerPrefs.GetFloat(PrefsKeys.SoundtrackVolume, 1));
            if (isInFirst && !videoStarted && !FindAnyObjectByType<DialogueManager>().dialoguing)
            {
                videoStarted = true;
                StartCoroutine(TriggerVideo());
            }
            if (videoPlayed == true)
            {

                SceneManager.LoadScene(Scenes.MainMenu);
            }
            if (isInside)
            {
                eIcon.SetActive(true);
                if (Input.GetKeyDown(KeyCode.E))
                {
                    eIconAnim.SetTrigger("triggered");
                    isInFirst = true;
                    TriggerDialogueBefore();
                    this.gameObject.GetComponent<SpriteRenderer>().enabled = false;
                }
            }
        }
        void OnTriggerEnter2D(Collider2D other)
        {
            if (other.gameObject.CompareTag(Tags.Player))
            {
                isInside = true;
            }
        }
        void OnTriggerExit2D(Collider2D other)
        {
            if (other.gameObject.CompareTag(Tags.Player))
            {
                isInside = false;
                eIcon.SetActive(false);
            }
        }
    }
}
