using UnityEngine;
using UnityEngine.UI;
using TheLastHope.Save;

namespace TheLastHope.UI
{
    [RequireComponent(typeof(Button))]
    public class DisableContinueButton : MonoBehaviour
    {
        // The save only changes when a scene loads, so checking once per enable is enough.
        private void OnEnable()
        {
            GetComponent<Button>().interactable = !SaveSystem.CheckContinueDisabled();
        }
    }
}
