using System.Collections;
using UnityEngine;
using UnityEngine.UI;

namespace TheLastHope.UI
{
    public class TextLanguageChanger : MonoBehaviour
    {


        [TextArea(3, 10)]
        public string portugueseText;
        [TextArea(3, 10)]
        public string englishText;
        private Text text;
        void Start()
        {
            text = GetComponent<Text>();
            if (PlayerPrefs.GetString(PrefsKeys.Language, Languages.Portuguese) == Languages.English)
            {
                text.text = englishText;
            }
            else
            {
                text.text = portugueseText;
            }
        }

        void Update()
        {
            if (PlayerPrefs.GetString(PrefsKeys.Language, Languages.Portuguese) == Languages.English)
            {
                text.text = englishText;
            }
            else
            {
                text.text = portugueseText;
            }

        }
    }
}
