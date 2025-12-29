from enum import Enum


class RenewalV2(Enum):
    happy_path_activities_ids = ['Activity_0y95e85', 'Activity_0lratq8',
                                 'Event_1l2pi7b', 'CallActivity_1q93kkg',
                                 'Activity_1nl1y8b']


class RenewalV3(Enum):
    happy_path_without_preview_activities_ids = ['Gateway_090o9d6', 'Gateway_0o96a6k', 'Activity_0a0rs7f',
                                                 'CallActivity_1fmzt5s', 'Activity_1gm4mec',
                                                 'CallActivity_1q93kkg']

    happy_path_black_list_ids = ['']

    happy_path_cancel_ids = ['Activity_0rwi5nu', 'Activity_0736ojd',
                             'Event_0n30rr0']
