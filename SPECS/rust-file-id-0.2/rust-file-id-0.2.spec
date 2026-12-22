# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name file-id
%global full_version 0.2.3
%global pkgname file-id-0.2

Name:           rust-file-id-0.2
Version:        0.2.3
Release:        %autorelease
Summary:        Rust crate "file-id"
License:        MIT OR Apache-2.0
URL:            https://github.com/notify-rs/notify
#!RemoteAsset:  sha256:e1fc6a637b6dc58414714eddd9170ff187ecb0933d4c7024d1abbd23a3cc26e9
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(windows-sys-0.60/default) >= 0.60.1
Requires:       crate(windows-sys-0.60/win32-foundation) >= 0.60.1
Requires:       crate(windows-sys-0.60/win32-storage-filesystem) >= 0.60.1

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "file-id"

%package     -n %{name}+serde
Summary:        Utility for reading inode numbers (Linux, MacOS) and file IDs (Windows) - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/default) >= 1.0.89
Requires:       crate(serde-1/derive) >= 1.0.89
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust file-id crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
