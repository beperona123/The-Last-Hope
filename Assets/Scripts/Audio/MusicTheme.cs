using UnityEngine;

namespace TheLastHope.Audio
{
    // Mantém a mesma trilha entre cenas sem reiniciar e destrói trilhas diferentes de cenas anteriores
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
