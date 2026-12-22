# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name aws-smithy-http
%global full_version 0.63.6
%global pkgname aws-smithy-http-0.63

Name:           rust-aws-smithy-http-0.63
Version:        0.63.6
Release:        %autorelease
Summary:        Rust crate "aws-smithy-http"
License:        Apache-2.0
URL:            https://github.com/smithy-lang/smithy-rs
#!RemoteAsset:  sha256:ba1ab2dc1c2c3749ead27180d333c42f11be8b0e934058fb4b2258ee8dbe5231
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(aws-smithy-runtime-api-1/client) >= 1.11.6
Requires:       crate(aws-smithy-runtime-api-1/default) >= 1.11.6
Requires:       crate(aws-smithy-runtime-api-1/http-1x) >= 1.11.6
Requires:       crate(aws-smithy-types-1/byte-stream-poll-next) >= 1.4.6
Requires:       crate(aws-smithy-types-1/default) >= 1.4.6
Requires:       crate(aws-smithy-types-1/http-body-1-x) >= 1.4.6
Requires:       crate(bytes-1/default) >= 1.11.1
Requires:       crate(bytes-utils-0.1/default) >= 0.1.0
Requires:       crate(futures-core-0.3/default) >= 0.3.31
Requires:       crate(futures-util-0.3) >= 0.3.29
Requires:       crate(http-1/default) >= 1.3.1
Requires:       crate(http-body-1/default) >= 1.0.1
Requires:       crate(http-body-util-0.1/default) >= 0.1.3
Requires:       crate(percent-encoding-2/default) >= 2.3.1
Requires:       crate(pin-project-lite-0.2/default) >= 0.2.14
Requires:       crate(pin-utils-0.1/default) >= 0.1.0
Requires:       crate(tracing-0.1/default) >= 0.1.44

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "aws-smithy-http"

%package     -n %{name}+aws-smithy-eventstream
Summary:        Smithy HTTP logic for smithy-rs - feature "aws-smithy-eventstream" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-smithy-eventstream-0.60/default) >= 0.60.20
Provides:       crate(%{pkgname}/aws-smithy-eventstream) = %{version}
Provides:       crate(%{pkgname}/event-stream) = %{version}

%description -n %{name}+aws-smithy-eventstream
This metapackage enables feature "aws-smithy-eventstream" for the Rust aws-smithy-http crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "event-stream" feature.

%package     -n %{name}+rt-tokio
Summary:        Smithy HTTP logic for smithy-rs - feature "rt-tokio"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(aws-smithy-types-1/byte-stream-poll-next) >= 1.4.6
Requires:       crate(aws-smithy-types-1/http-body-1-x) >= 1.4.6
Requires:       crate(aws-smithy-types-1/rt-tokio) >= 1.4.6
Provides:       crate(%{pkgname}/rt-tokio) = %{version}

%description -n %{name}+rt-tokio
This metapackage enables feature "rt-tokio" for the Rust aws-smithy-http crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
