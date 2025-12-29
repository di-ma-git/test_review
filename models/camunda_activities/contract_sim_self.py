from enum import Enum


class ContractSimSelfV3(Enum):
    happy_path_activities_ids = ['Activity_0pfhb0x', 'Activity_1g2f3jp',
                                 'Activity_0octp2t', 'ServiceTask_03ea9le',
                                 'Activity_1c9iqgr', 'Activity_0z46xep',
                                 'Activity_170iy9w', 'Event_0pphppq']

    happy_path_cancel_ids = ['Activity_0tqxbsm', 'Activity_0736ojd',
                             'Gateway_1dpi5r3', 'Event_0pphppq']

    negative_simRegistrationDelegate_ids = ['Activity_0octp2t', 'Activity_1bae4us',
                                            'Activity_0z46xep', 'Activity_170iy9w',
                                            'Event_0pphppq']

    negative_statusRegisterSimV2Delegate_ids = ['Activity_0octp2t', 'Activity_154b3z0',
                                            'Activity_0z46xep', 'Activity_170iy9w',
                                            'Event_0pphppq']

    negative_addToFamilyDelegate_ids = ['Activity_0octp2t', 'Activity_1vsjgft',
                                            'Activity_0z46xep', 'Activity_170iy9w',
                                            'Event_0pphppq']

class ContractSimSelfV2(Enum):
    happy_path_activities_ids = ['Activity_0pfhb0x', 'Activity_1g2f3jp',
                                 'Activity_0octp2t', 'ServiceTask_03ea9le',
                                 'Activity_1c9iqgr', 'Activity_0z46xep',
                                 'Activity_1swuxa6', 'Event_0pphppq']

    happy_path_cancel_ids = ['Activity_0tqxbsm', 'Activity_0736ojd',
                             'Gateway_1dpi5r3', 'Event_0pphppq']

    negative_simRegistrationDelegate_ids = ['Activity_0octp2t', 'Activity_1bae4us',
                                            'Activity_0z46xep', 'Activity_1swuxa6',
                                            'Event_0pphppq']

    negative_statusRegisterSimV2Delegate_ids = ['Activity_0octp2t', 'Activity_154b3z0',
                                            'Activity_0z46xep', 'Activity_1swuxa6',
                                            'Event_0pphppq']

    negative_addToFamilyDelegate_ids = ['Activity_0octp2t', 'Activity_1vsjgft',
                                            'Activity_0z46xep', 'Activity_1swuxa6',
                                            'Event_0pphppq']
