using System.Collections;
using UnityEngine;
using UnityEngine.UI;

namespace TheLastHope.Audio
{
    public class VolumeController : MonoBehaviour
    {

        private Slider fX;
        private Slider sT;

        void Start()
        {
            fX = this.gameObject.transform.GetChild(0).GetComponent<Slider>();
            sT = this.gameObject.transform.GetChild(1).GetComponent<Slider>();
            fX.value = PlayerPrefs.GetFloat(PrefsKeys.EffectsVolume, 1);
            sT.value = PlayerPrefs.GetFloat(PrefsKeys.SoundtrackVolume, 1);
        }

        public void OnEffectsVolumeChange()
        {
            Volume.OnFXVolumeChange(fX.value);
        }
        public void OnSoundtrackVolumeChange()
        {
            Volume.OnSTVolumeChange(sT.value);
        }

    }
}
