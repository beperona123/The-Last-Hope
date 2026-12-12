using System.Collections;
using UnityEngine;

namespace TheLastHope.Dialogues
{
    [System.Serializable]
    public class Dialogue
    {
        public string[] names;
        [TextArea(3, 10)]
        public string[] englishSentences;
        [TextArea(3, 10)]
        public string[] portugueseSentences;


    }
}
