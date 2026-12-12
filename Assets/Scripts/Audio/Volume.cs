using System.Collections;
using UnityEngine;

namespace TheLastHope.Audio
{
    public class Volume : MonoBehaviour
    {
        public static float fXVolume;
        public static float sTVolume;

        public static void OnFXVolumeChange(float effectVolume)
        {
            fXVolume = effectVolume;
            PlayerPrefs.SetFloat(PrefsKeys.EffectsVolume, fXVolume);
        }
        public static void OnSTVolumeChange(float SoundtrackVolume)
        {
            sTVolume = SoundtrackVolume;
            PlayerPrefs.SetFloat(PrefsKeys.SoundtrackVolume, sTVolume);
        }

    }
}
