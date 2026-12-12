using UnityEngine;

namespace TheLastHope.Audio
{
    // One soundtrack object per scene, tagged "Music". It survives scene loads so the
    // track does not restart, and it replaces any other theme that was playing.
    public class MusicTheme : MonoBehaviour
    {
        private AudioSource audioSource;

        private void Awake()
        {
            audioSource = GetComponent<AudioSource>();

            foreach (GameObject music in GameObject.FindGameObjectsWithTag(Tags.Music))
            {
                if (music == gameObject)
                {
                    continue;
                }

                if (music.name == name)
                {
                    // The same theme is already playing from the previous scene.
                    Destroy(gameObject);
                    return;
                }

                Destroy(music);
            }

            DontDestroyOnLoad(gameObject);
        }

        private void Update()
        {
            audioSource.volume = PlayerPrefs.GetFloat(PrefsKeys.SoundtrackVolume, 1);
        }

        public void Stop()
        {
            audioSource.Stop();
        }
    }
}
