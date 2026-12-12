using System.Collections;
using UnityEngine;

namespace TheLastHope.UI
{
    public class Language : MonoBehaviour
    {
        public static bool isEnglish = false;

        public static void ChangeToEnglish()
        {
            isEnglish = true;
            PlayerPrefs.SetString(PrefsKeys.Language, Languages.English);
        }
        public static void ChangeToPortuguese()
        {
            isEnglish = false;
            PlayerPrefs.SetString(PrefsKeys.Language, Languages.Portuguese);
        }
    }
}
